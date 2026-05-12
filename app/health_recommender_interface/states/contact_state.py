import reflex as rx
import asyncio
from sqlalchemy import text
from health_recommender_interface.states.auth_state import DB_URL
from health_recommender_interface.utils.email_service import send_contact_email


class ContactState(rx.State):
    is_processing: bool = False

    @rx.event
    async def submit_contact(self, form_data: dict):
        self.is_processing = True
        yield

        name = form_data.get("name", "").strip()
        email = form_data.get("email", "").strip()
        subject = form_data.get("subject", "Technical Support")
        message = form_data.get("message", "").strip()

        if not name or not email or not message:
            self.is_processing = False
            yield rx.toast.warning(
                "Please fill in all required fields (Name, Email, and Message).",
                duration=3000,
                close_button=True,
            )
            return

        try:
            async with rx.asession(DB_URL) as session:
                await session.execute(
                    text("""
                    CREATE TABLE IF NOT EXISTS contact_messages (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        email TEXT NOT NULL,
                        subject TEXT,
                        message TEXT NOT NULL,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                """)
                )
                await session.execute(
                    text(
                        "INSERT INTO contact_messages (name, email, subject, message) VALUES (:name, :email, :subject, :message)"
                    ),
                    {
                        "name": name,
                        "email": email,
                        "subject": subject,
                        "message": message,
                    },
                )
                await session.commit()
        except Exception as e:
            print(f"Database error: {e}")
            # We continue to try sending the email even if DB fails

        # Send real email via thread to keep UI responsive
        success = await asyncio.to_thread(send_contact_email, name, email, subject, message)
        
        self.is_processing = False
        if success:
            yield rx.toast.success(
                "Thank you for reaching out! Your message has been sent. 💌 (Please check your spam folder if you don't see it)",
                duration=7000,
                close_button=True,
            )
        else:
            yield rx.toast.error(
                "Failed to send email. Please check the SMTP configuration in .env.",
                duration=7000,
                close_button=True,
            )