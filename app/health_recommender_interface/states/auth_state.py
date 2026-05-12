import reflex as rx
import hashlib
import os
import uuid
import asyncio
from sqlalchemy import text
import logging
from health_recommender_interface.utils.email_service import send_verification_email

SALT = "healthai_salt_123!"
DB_URL = "sqlite+aiosqlite:///healthai.db"


def hash_password(password: str) -> str:
    return hashlib.sha256(f"{SALT}{password}".encode()).hexdigest()


class AuthState(rx.State):
    logged_in: bool = False
    current_user: dict = {}
    login_error: str = ""
    register_error: str = ""
    verification_email: str = ""
    verification_token_input: str = ""
    verification_error: str = ""
    verification_success: bool = False
    show_verification_notice: bool = False

    edit_age: str = ""
    edit_gender: str = ""
    edit_phone: str = ""
    edit_bio: str = ""
    show_logout_dialog: bool = False

    @rx.event
    def toggle_logout_dialog(self):
        self.show_logout_dialog = not self.show_logout_dialog

    @rx.event
    def set_show_logout_dialog(self, val: bool):
        self.show_logout_dialog = val

    @rx.event
    def set_edit_age(self, val: str):
        self.edit_age = val

    @rx.event
    def set_edit_gender(self, val: str):
        self.edit_gender = val

    @rx.event
    def set_edit_phone(self, val: str):
        self.edit_phone = val

    @rx.event
    def set_edit_bio(self, val: str):
        self.edit_bio = val

    @rx.event
    async def seed_admin(self):
        async with rx.asession(DB_URL) as session:
            await session.execute(
                text("""
                CREATE TABLE IF NOT EXISTS "user" (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username VARCHAR NOT NULL UNIQUE,
                    email VARCHAR NOT NULL UNIQUE,
                    password_hash VARCHAR NOT NULL,
                    role VARCHAR NOT NULL DEFAULT 'user',
                    profile_picture VARCHAR,
                    theme_preference VARCHAR NOT NULL DEFAULT 'dark',
                    is_verified BOOLEAN DEFAULT 0,
                    verification_token VARCHAR,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)
            )
            try:
                await session.execute(text('ALTER TABLE "user" ADD COLUMN age VARCHAR'))
                await session.execute(text('ALTER TABLE "user" ADD COLUMN gender VARCHAR'))
                await session.execute(text('ALTER TABLE "user" ADD COLUMN phone VARCHAR'))
                await session.execute(text('ALTER TABLE "user" ADD COLUMN bio TEXT'))
            except Exception:
                pass
            await session.commit()
            await session.execute(
                text("""
                CREATE TABLE IF NOT EXISTS user_activities (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_email TEXT NOT NULL,
                    activity_type TEXT NOT NULL,
                    activity_data TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """)
            )
            await session.execute(
                text("""
                CREATE TABLE IF NOT EXISTS predictions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_email TEXT,
                    disease TEXT NOT NULL,
                    confidence REAL,
                    risk_level TEXT,
                    symptoms TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """)
            )
            await session.execute(
                text("""
                CREATE TABLE IF NOT EXISTS recommendations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_email TEXT,
                    medicine_name TEXT NOT NULL,
                    recommendation_type TEXT,
                    score REAL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """)
            )
            await session.execute(
                text("""
                CREATE TABLE IF NOT EXISTS user_preferences (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_email TEXT NOT NULL,
                    tracked_diseases TEXT,
                    health_conditions TEXT,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """)
            )
            await session.commit()
            
            # --- SEED ADMIN ---
            admin_email = 'safae@medicare.com'
            result = await session.execute(
                text("SELECT id, role FROM \"user\" WHERE email = :email"),
                {"email": admin_email}
            )
            admin_row = result.first()
            if not admin_row:
                pwd_hash = hash_password("admin123")
                await session.execute(
                    text("""
                    INSERT INTO "user" (username, email, password_hash, role, is_verified, profile_picture) 
                    VALUES ('Safae', :email, :pwd, 'admin', 1, 'admin_avatar.jpeg')
                """),
                    {"email": admin_email, "pwd": pwd_hash},
                )
            elif admin_row[1] != 'admin':
                # Force upgrade to admin role if user already exists
                await session.execute(
                    text("UPDATE \"user\" SET role = 'admin' WHERE id = :id"),
                    {"id": admin_row[0]}
                )
            
            # --- SEED ANALYST ---
            analyst_email = 'analyst@medicare.com'
            analyst_result = await session.execute(
                text("SELECT id, role FROM \"user\" WHERE email = :email"),
                {"email": analyst_email}
            )
            analyst_row = analyst_result.first()
            if not analyst_row:
                analyst_pwd_hash = hash_password("analyst123")
                await session.execute(
                    text("""
                    INSERT INTO "user" (username, email, password_hash, role, is_verified, profile_picture) 
                    VALUES ('Analyst', :email, :pwd, 'data_analyst', 1, 'analyst_avatar.png')
                """),
                    {"email": analyst_email, "pwd": analyst_pwd_hash},
                )
            elif analyst_row[1] != 'data_analyst':
                # Force upgrade to data_analyst role
                await session.execute(
                    text("UPDATE \"user\" SET role = 'data_analyst' WHERE id = :id"),
                    {"id": analyst_row[0]}
                )
            
            await session.commit()

    @rx.event
    def logout(self):
        self.logged_in = False
        self.current_user = {}
        yield rx.toast.info(
            "You have been logged out", duration=3000, close_button=True
        )
        yield rx.redirect("/login")

    @rx.event
    def check_auth(self):
        if not self.logged_in:
            yield rx.toast.warning(
                "Please log in to access this service 🔒",
                duration=4000,
                close_button=True,
            )
            yield rx.redirect("/login")
        else:
            role = self.current_user.get("role", "user")
            if role == "admin":
                yield rx.redirect("/admin")
            elif role == "data_analyst":
                yield rx.redirect("/analyst")

    @rx.event
    def redirect_if_logged_in(self):
        if self.logged_in:
            role = self.current_user.get("role", "user")
            if role == "admin":
                return rx.redirect("/admin")
            elif role == "data_analyst":
                return rx.redirect("/analyst")
            return rx.redirect("/about")

    @rx.event
    def check_user_only(self):
        if not self.logged_in:
            yield rx.toast.warning("Please log in 🔒", duration=3000)
            yield rx.redirect("/login")
        elif self.current_user.get("role") == "admin":
            yield rx.redirect("/admin")
        elif self.current_user.get("role") == "data_analyst":
            yield rx.redirect("/analyst")

    @rx.event
    def root_redirect(self):
        if not self.logged_in:
            return rx.redirect("/login")
        
        role = self.current_user.get("role", "user")
        if role == "admin":
            return rx.redirect("/admin")
        elif role == "data_analyst":
            return rx.redirect("/analyst")
        else:
            return rx.redirect("/about")

    @rx.event
    def check_not_staff(self):
        if self.logged_in:
            role = self.current_user.get("role", "user")
            if role == "admin":
                yield rx.redirect("/admin")
            elif role == "data_analyst":
                yield rx.redirect("/analyst")

    @rx.event
    def check_staff(self):
        if not self.logged_in:
            yield rx.toast.warning("Please log in", duration=3000)
            yield rx.redirect("/login")
        elif self.current_user.get("role") not in ["admin", "data_analyst"]:
            yield rx.toast.error("Access denied.", duration=3000)
            yield rx.redirect("/about")

    @rx.event
    def check_admin(self):
        if not self.logged_in:
            yield rx.toast.warning(
                "Please log in to access this service 🔒",
                duration=4000,
                close_button=True,
            )
            yield rx.redirect("/login")
        elif self.current_user.get("role") != "admin":
            yield rx.toast.error(
                "Access denied. Admin privileges required.",
                duration=4000,
                close_button=True,
            )
            yield rx.redirect("/app")

    @rx.event
    def check_analyst(self):
        if not self.logged_in:
            yield rx.toast.warning(
                "Please log in to access this service 🔒",
                duration=4000,
                close_button=True,
            )
            yield rx.redirect("/login")
        elif self.current_user.get("role") not in ["admin", "data_analyst"]:
            yield rx.toast.error(
                "Access denied. Analyst privileges required.",
                duration=4000,
                close_button=True,
            )
            yield rx.redirect("/app")

    @rx.event
    async def login(self, form_data: dict):
        self.login_error = ""
        email = form_data.get("email", "")
        password = form_data.get("password", "")
        if not email or not password:
            self.login_error = "Please fill in all fields."
            return
        pwd_hash = hash_password(password)
        async with rx.asession(DB_URL) as session:
            result = await session.execute(
                text("""
                SELECT id, username, email, role, profile_picture, theme_preference, is_verified, age, gender, phone, bio
                FROM "user" 
                WHERE email = :email AND password_hash = :pwd
            """),
                {"email": email, "pwd": pwd_hash},
            )
            user_row = result.first()
            if user_row:
                if not user_row[6]:
                    self.verification_email = email
                    self.login_error = "Please verify your email first."
                    yield rx.redirect("/verify")
                    return
                self.current_user = {
                    "id": user_row[0],
                    "username": user_row[1],
                    "email": user_row[2],
                    "role": user_row[3],
                    "profile_picture": user_row[4] or "",
                    "theme_preference": user_row[5],
                    "age": user_row[7] or "",
                    "gender": user_row[8] or "",
                    "phone": user_row[9] or "",
                    "bio": user_row[10] or "",
                }
                self.edit_age = self.current_user["age"]
                self.edit_gender = self.current_user["gender"]
                self.edit_phone = self.current_user["phone"]
                self.edit_bio = self.current_user["bio"]
                self.logged_in = True
                from health_recommender_interface.states.theme_state import ThemeState

                theme_state = await self.get_state(ThemeState)
                theme_state.theme = self.current_user["theme_preference"]
                role = self.current_user["role"]
                yield rx.toast.success(
                    "Welcome back!", duration=3000, close_button=True
                )
                if role == "admin":
                    yield rx.redirect("/admin")
                elif role == "data_analyst":
                    yield rx.redirect("/analyst")
                else:
                    yield rx.redirect("/about")
            else:
                self.login_error = "Invalid email or password."

    @rx.event
    async def verify_email(self, form_data: dict):
        token = form_data.get("token", "").strip()
        if not token:
            self.verification_error = "Please enter the verification code."
            return
        async with rx.asession(DB_URL) as session:
            result = await session.execute(
                text(
                    'SELECT id, username, email, role, profile_picture, theme_preference, is_verified, age, gender, phone, bio FROM "user" WHERE email = :email AND verification_token = :token'
                ),
                {"email": self.verification_email, "token": token},
            )
            user_row = result.first()
            if user_row:
                await session.execute(
                    text(
                        'UPDATE "user" SET is_verified = 1, verification_token = NULL WHERE email = :email'
                    ),
                    {"email": self.verification_email},
                )
                await session.commit()
                self.current_user = {
                    "id": user_row[0],
                    "username": user_row[1],
                    "email": user_row[2],
                    "role": user_row[3],
                    "profile_picture": user_row[4] or "",
                    "theme_preference": user_row[5],
                    "age": user_row[7] or "",
                    "gender": user_row[8] or "",
                    "phone": user_row[9] or "",
                    "bio": user_row[10] or "",
                }
                self.edit_age = self.current_user["age"]
                self.edit_gender = self.current_user["gender"]
                self.edit_phone = self.current_user["phone"]
                self.edit_bio = self.current_user["bio"]
                self.logged_in = True
                self.verification_success = True
                self.show_verification_notice = False
                yield rx.toast.success(
                    "Email verified! Welcome!",
                    duration=3000,
                    close_button=True,
                )
                role = user_row[3]
                if role == "admin":
                    yield rx.redirect("/admin")
                elif role == "data_analyst":
                    yield rx.redirect("/analyst")
                else:
                    yield rx.redirect("/about")
            else:
                self.verification_error = (
                    "Invalid verification code. Please try again."
                )

    @rx.event
    async def bypass_verification(self):
        """Bypass email verification for development environments"""
        if not self.verification_email:
             yield rx.toast.error("No pending verification found.")
             return
             
        async with rx.asession(DB_URL) as session:
            await session.execute(
                text('UPDATE "user" SET is_verified = 1 WHERE email = :email'),
                {"email": self.verification_email}
            )
            await session.commit()
            
        yield rx.toast.success("DEBUG: Account verified automatically! 🚀", duration=5000)
        yield rx.redirect("/login")

    @rx.event
    async def resend_verification(self):
        if not self.verification_email:
            return
        import random

        new_token = str(random.randint(100000, 999999))
        async with rx.asession(DB_URL) as session:
            await session.execute(
                text(
                    'UPDATE "user" SET verification_token = :token WHERE email = :email'
                ),
                {"email": self.verification_email, "token": new_token},
            )
            await session.commit()
        asyncio.create_task(asyncio.to_thread(send_verification_email, self.verification_email, new_token))
        yield rx.toast.success(
            "A new verification code has been sent to your email. 💌",
            duration=5000,
            close_button=True,
        )

    @rx.event
    async def register(self, form_data: dict):
        self.register_error = ""
        username = form_data.get("username", "")
        email = form_data.get("email", "")
        password = form_data.get("password", "")
        confirm = form_data.get("confirm_password", "")
        if not username or not email or (not password):
            self.register_error = "Please fill in all fields."
            return
        if password != confirm:
            self.register_error = "Passwords do not match."
            return
        if len(password) < 8:
            self.register_error = "Password must be at least 8 characters long."
            return
        import re
        if not re.search(r"[A-Z]", password):
            self.register_error = "Password must contain at least one uppercase letter."
            return
        if not re.search(r"[a-z]", password):
            self.register_error = "Password must contain at least one lowercase letter."
            return
        if not re.search(r"\d", password):
            self.register_error = "Password must contain at least one number."
            return
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            self.register_error = "Password must contain at least one special character."
            return
        import random

        token = str(random.randint(100000, 999999))
        async with rx.asession(DB_URL) as session:
            result = await session.execute(
                text(
                    'SELECT id FROM "user" WHERE email = :email OR username = :username'
                ),
                {"email": email, "username": username},
            )
            if result.first():
                self.register_error = "Email or Username already exists."
                return
            pwd_hash = hash_password(password)
            await session.execute(
                text("""
                INSERT INTO "user" (username, email, password_hash, verification_token, is_verified) 
                VALUES (:username, :email, :pwd, :token, 0)
            """),
                {
                    "username": username,
                    "email": email,
                    "pwd": pwd_hash,
                    "token": token,
                },
            )
            await session.commit()
        self.verification_email = email
        self.show_verification_notice = True
        asyncio.create_task(asyncio.to_thread(send_verification_email, email, token))
        yield rx.toast.success(
            f"Account created! ✨ [DEV MODE] Your code is: {token}",
            duration=10000,
            close_button=True,
        )
        yield rx.redirect("/verify")

    @rx.event
    async def save_profile(self):
        if not self.logged_in:
            return
        async with rx.asession(DB_URL) as session:
            await session.execute(
                text('UPDATE "user" SET age = :age, gender = :gender, phone = :phone, bio = :bio WHERE id = :id'),
                {
                    "age": self.edit_age,
                    "gender": self.edit_gender,
                    "phone": self.edit_phone,
                    "bio": self.edit_bio,
                    "id": self.current_user["id"],
                }
            )
            await session.commit()
            self.current_user["age"] = self.edit_age
            self.current_user["gender"] = self.edit_gender
            self.current_user["phone"] = self.edit_phone
            self.current_user["bio"] = self.edit_bio
        yield rx.toast.success("Done", duration=3000, close_button=True)

    @rx.event
    async def update_profile(self, field: str, value: str):
        if not self.logged_in:
            return
        async with rx.asession(DB_URL) as session:
            query = f'UPDATE "user" SET {field} = :val WHERE id = :id'
            await session.execute(
                text(query), {"val": value, "id": self.current_user["id"]}
            )
            await session.commit()
            self.current_user[field] = value

    @rx.event
    async def upload_profile_picture(self, files: list[rx.UploadFile]):
        if not self.logged_in or not files:
            return
        file = files[0]
        upload_data = await file.read()
        upload_dir = rx.get_upload_dir()
        upload_dir.mkdir(parents=True, exist_ok=True)
        ext = os.path.splitext(file.filename)[1]
        filename = (
            f"avatar_{self.current_user['id']}_{uuid.uuid4().hex[:8]}{ext}"
        )
        file_path = upload_dir / filename
        with file_path.open("wb") as f:
            f.write(upload_data)
        await self.update_profile("profile_picture", filename)