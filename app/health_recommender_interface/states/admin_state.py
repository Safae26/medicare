import reflex as rx
import json
from sqlalchemy import text
from health_recommender_interface.states.auth_state import DB_URL, hash_password
from health_recommender_interface.data.model_loader import get_all_diseases


class AdminState(rx.State):
    users: list[dict] = []
    diseases_data: list[dict] = []
    edit_disease: dict = {}
    new_disease_name: str = ""
    new_medicine: str = ""
    new_food_eat: str = ""
    new_food_avoid: str = ""
    new_precaution: str = ""
    stats: dict = {
        "total_users": 0,
        "total_diseases": 0,
        "total_items": 0,
        "users_by_role": {},
    }
    
    new_user_username: str = ""
    new_user_email: str = ""
    new_user_password: str = ""
    new_user_role: str = "user"
    
    edit_user_id: int = 0
    edit_user_username: str = ""
    edit_user_email: str = ""
    edit_user_role: str = "user"

    admin_section: str = "overview"
    analyst_section: str = "overview"

    def set_analyst_section(self, section: str):
        self.analyst_section = section
    recent_activities: list[dict[str, str]] = []
    activity_page: int = 1
    total_activity_pages: int = 1
    activities_per_page: int = 10

    async def log_activity(self, user: str, action: str, icon: str, color: str):
        async with rx.asession(DB_URL) as session:
            await session.execute(
                text("""
                INSERT INTO activity_log (user, action, icon, color)
                VALUES (:user, :action, :icon, :color)
            """),
                {"user": user, "action": action, "icon": icon, "color": color},
            )
            await session.commit()

    @rx.var
    def role_chart_data(self) -> list[dict[str, str | int]]:
        """Return role distribution as chart data."""
        roles = {"admin": 0, "user": 0, "data_analyst": 0}
        for u in self.users:
            r = u.get("role", "user")
            roles[r] = roles.get(r, 0) + 1
        return [
            {"role": k.replace("_", " ").title(), "count": v}
            for k, v in roles.items()
        ]

    @rx.var
    def disease_chart_data(self) -> list[dict[str, str | int]]:
        """Return top 10 diseases by total item count for chart."""
        data = []
        for d in self.diseases_data[:10]:
            total = (
                len(d.get("medicines", []))
                + len(d.get("foods_to_eat", []))
                + len(d.get("foods_to_avoid", []))
                + len(d.get("precautions", []))
            )
            data.append({"name": d["name"][:12], "items": total})
        return data

    @rx.var
    def category_chart_data(self) -> list[dict[str, str | int]]:
        """Return item distribution by category."""
        total_medicines = 0
        total_foods_eat = 0
        total_foods_avoid = 0
        total_precautions = 0
        for d in self.diseases_data:
            total_medicines += len(d.get("medicines", []))
            total_foods_eat += len(d.get("foods_to_eat", []))
            total_foods_avoid += len(d.get("foods_to_avoid", []))
            total_precautions += len(d.get("precautions", []))
        return [
            {"category": "Meds", "count": total_medicines},
            {"category": "Foods+", "count": total_foods_eat},
            {"category": "Foods-", "count": total_foods_avoid},
            {"category": "Advice", "count": total_precautions},
        ]

    @rx.event
    def set_admin_section(self, section: str):
        self.admin_section = section

    @rx.event
    async def load_admin_data(self):
        async with rx.asession(DB_URL) as session:
            await session.execute(
                text("""
                CREATE TABLE IF NOT EXISTS activity_log (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user VARCHAR NOT NULL,
                    action VARCHAR NOT NULL,
                    icon VARCHAR NOT NULL,
                    color VARCHAR NOT NULL,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)
            )
            await session.execute(
                text("""
                CREATE TABLE IF NOT EXISTS disease_override (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    disease_name VARCHAR NOT NULL UNIQUE,
                    medicines TEXT,
                    foods_to_eat TEXT,
                    foods_to_avoid TEXT,
                    precautions TEXT,
                    is_custom BOOLEAN DEFAULT 0,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)
            )
            await session.commit()
            
            # Seed initial activity if empty
            res = await session.execute(text("SELECT COUNT(*) FROM activity_log"))
            if res.scalar() == 0:
                await session.execute(text("""
                    INSERT INTO activity_log (user, action, icon, color) VALUES 
                    ('System', 'Platform Initialized', 'circle-check', 'text-emerald-400'),
                    ('Safae', 'Registered as Admin', 'user-plus', 'text-cyan-400')
                """))
                await session.commit()

            result = await session.execute(
                text('SELECT id, username, email, role, created_at FROM "user"')
            )
            rows = result.all()
            from health_recommender_interface.states.auth_state import AuthState
            auth = await self.get_state(AuthState)
            current_id = auth.current_user.get("id", 0)

            self.users = [
                {
                    "id": r[0],
                    "username": r[1],
                    "email": r[2],
                    "role": r[3],
                    "created_at": str(r[4]),
                }
                for r in rows if r[0] != current_id
            ]
            self.stats["total_users"] = len(self.users)
            roles = {}
            for u in self.users:
                r = u["role"]
                roles[r] = roles.get(r, 0) + 1
            self.stats["users_by_role"] = roles
            
            yield AdminState.load_activities
            self.load_diseases_for_crud()

    @rx.event
    async def load_activities(self):
        async with rx.asession(DB_URL) as session:
            # Get total count
            count_res = await session.execute(text("SELECT COUNT(*) FROM activity_log"))
            total_count = count_res.scalar()
            self.total_activity_pages = (total_count + self.activities_per_page - 1) // self.activities_per_page
            if self.total_activity_pages < 1: self.total_activity_pages = 1
            
            offset = (self.activity_page - 1) * self.activities_per_page
            act_res = await session.execute(
                text("SELECT user, action, created_at, icon, color FROM activity_log ORDER BY created_at DESC LIMIT :limit OFFSET :offset"),
                {"limit": self.activities_per_page, "offset": offset}
            )
            self.recent_activities = [
                {
                    "user": r[0],
                    "action": r[1],
                    "time": str(r[2]),
                    "icon": r[3],
                    "color": r[4],
                }
                for r in act_res.all()
            ]

    @rx.event
    async def set_activity_page(self, page: int):
        if 1 <= page <= self.total_activity_pages:
            self.activity_page = page
            yield AdminState.load_activities

    @rx.event
    async def clear_activity_history(self):
        async with rx.asession(DB_URL) as session:
            await session.execute(text("DELETE FROM activity_log"))
            await session.commit()
        from health_recommender_interface.states.auth_state import AuthState
        auth = await self.get_state(AuthState)
        admin_name = auth.current_user.get("username", "Admin")
        await self.log_activity(admin_name, "Cleared Activity History", "trash-2", "text-red-400")
        self.activity_page = 1
        yield AdminState.load_activities
        yield rx.toast.success("Activity history cleared", duration=3000)

    @rx.event
    def export_data_as_json(self):
        """Export diseases data as JSON."""
        data_str = json.dumps(self.diseases_data, indent=4)
        return rx.download(
            data=data_str,
            filename="medicare_knowledge_base.json",
        )

    @rx.event
    def export_user_log_as_csv(self):
        """Export activity logs as CSV."""
        import csv
        import io
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["User", "Action", "Time", "Icon"])
        for act in self.recent_activities:
            writer.writerow([act["user"], act["action"], act["time"], act["icon"]])
        
        return rx.download(
            data=output.getvalue(),
            filename="medicare_activity_log.csv",
        )

    @rx.event
    def load_diseases_for_crud(self):
        base_diseases = get_all_diseases()
        self.diseases_data = []
        total_items = 0
        for d in base_diseases:
            disease = {
                "name": d["name"],
                "medicines": d["medicines"],
                "foods_to_eat": d["foods_to_eat"],
                "foods_to_avoid": d["foods_to_avoid"],
                "precautions": d["precautions"],
                "is_custom": False,
            }
            self.diseases_data.append(disease)
            total_items += (
                len(d["medicines"])
                + len(d["foods_to_eat"])
                + len(d["foods_to_avoid"])
                + len(d["precautions"])
            )
        self.stats["total_diseases"] = len(self.diseases_data)
        self.stats["total_items"] = total_items

    @rx.event
    async def delete_user(self, user_id: int):
        async with rx.asession(DB_URL) as session:
            await session.execute(
                text('DELETE FROM "user" WHERE id = :id'), {"id": user_id}
            )
            await session.commit()
        from health_recommender_interface.states.auth_state import AuthState
        auth = await self.get_state(AuthState)
        admin_name = auth.current_user.get("username", "Admin")
        await self.log_activity(admin_name, f"Deleted User ID: {user_id}", "user-minus", "text-red-400")
        yield AdminState.load_activities
        yield AdminState.load_admin_data
        yield rx.toast.success(
            "User deleted successfully", duration=3000, close_button=True
        )

    @rx.event
    async def change_role(self, user_id: int, new_role: str):
        async with rx.asession(DB_URL) as session:
            await session.execute(
                text('UPDATE "user" SET role = :role WHERE id = :id'),
                {"role": new_role, "id": user_id},
            )
            await session.commit()
        from health_recommender_interface.states.auth_state import AuthState
        auth = await self.get_state(AuthState)
        admin_name = auth.current_user.get("username", "Admin")
        await self.log_activity(admin_name, f"Changed Role of ID {user_id} to {new_role}", "shield", "text-blue-400")
        yield AdminState.load_activities
        yield AdminState.load_admin_data
        yield rx.toast.success(
            "User role updated", duration=3000, close_button=True
        )

    @rx.event
    def set_new_user_field(self, field: str, value: str):
        if field == "username":
            self.new_user_username = value
        elif field == "email":
            self.new_user_email = value
        elif field == "password":
            self.new_user_password = value
        elif field == "role":
            self.new_user_role = value

    @rx.event
    async def create_user(self):
        if not self.new_user_username or not self.new_user_email or not self.new_user_password:
            yield rx.toast.error("Please fill in all fields", duration=3000, close_button=True)
            return
            
        pwd_hash = hash_password(self.new_user_password)
        
        async with rx.asession(DB_URL) as session:
            try:
                await session.execute(
                    text("""
                        INSERT INTO "user" (username, email, password_hash, role, is_verified) 
                        VALUES (:username, :email, :pwd, :role, 1)
                    """),
                    {
                        "username": self.new_user_username,
                        "email": self.new_user_email,
                        "pwd": pwd_hash,
                        "role": self.new_user_role
                    }
                )
                await session.commit()
            except Exception as e:
                yield rx.toast.error("Username or email already exists", duration=3000, close_button=True)
                return
                
        from health_recommender_interface.states.auth_state import AuthState
        auth = await self.get_state(AuthState)
        admin_name = auth.current_user.get("username", "Admin")
        await self.log_activity(admin_name, f"Created User: {self.new_user_username}", "user-plus", "text-cyan-400")
        yield AdminState.load_activities
        
        self.new_user_username = ""
        self.new_user_email = ""
        self.new_user_password = ""
        self.new_user_role = "user"
        
        yield AdminState.load_admin_data
        yield rx.toast.success("User created successfully", duration=3000, close_button=True)

    @rx.event
    def start_edit_user(self, user_id: int, username: str, email: str, role: str):
        self.edit_user_id = user_id
        self.edit_user_username = username
        self.edit_user_email = email
        self.edit_user_role = role

    @rx.event
    def set_edit_user_field(self, field: str, value: str):
        if field == "username":
            self.edit_user_username = value
        elif field == "email":
            self.edit_user_email = value
        elif field == "role":
            self.edit_user_role = value

    @rx.event
    async def save_user_edit(self):
        if not self.edit_user_username or not self.edit_user_email:
            yield rx.toast.error("Username and email cannot be empty", duration=3000, close_button=True)
            return
            
        async with rx.asession(DB_URL) as session:
            try:
                await session.execute(
                    text('UPDATE "user" SET username = :username, email = :email, role = :role WHERE id = :id'),
                    {
                        "username": self.edit_user_username,
                        "email": self.edit_user_email,
                        "role": self.edit_user_role,
                        "id": self.edit_user_id
                    }
                )
                await session.commit()
            except Exception as e:
                yield rx.toast.error("Username or email already exists", duration=3000, close_button=True)
                return
                
        from health_recommender_interface.states.auth_state import AuthState
        auth = await self.get_state(AuthState)
        admin_name = auth.current_user.get("username", "Admin")
        await self.log_activity(admin_name, f"Updated User: {self.edit_user_username}", "pencil", "text-blue-400")
        yield AdminState.load_activities

        yield AdminState.load_admin_data
        yield rx.toast.success("User updated successfully", duration=3000, close_button=True)

    @rx.event
    def set_new_disease_name(self, val: str):
        self.new_disease_name = val

    @rx.event
    async def add_disease(self):
        if not self.new_disease_name:
            return
        async with rx.asession(DB_URL) as session:
            await session.execute(
                text("""
                INSERT INTO disease_override (disease_name, medicines, foods_to_eat, foods_to_avoid, precautions, is_custom)
                VALUES (:name, '[]', '[]', '[]', '[]', 1)
            """),
                {"name": self.new_disease_name},
            )
            await session.commit()
        self.new_disease_name = ""
        yield AdminState.load_admin_data
        yield rx.toast.success(
            "Disease added successfully", duration=3000, close_button=True
        )