from fastapi_mail import FastMail, MessageSchema
from app.email_config import conf

async def send_email(email: str, user_id: int):
    print("📧 Sending email to:", email)

    link = f"https://85ef-152-59-172-108.ngrok-free.app/track/{user_id}"

    message = MessageSchema(
        subject="Security Alert",
        recipients=[email],
        body=f"""
        <h3>Test Email</h3>
        <a href="{link}">Click Here</a>
        """,
        subtype="html"
    )

    fm = FastMail(conf)
    await fm.send_message(message)

    print("✅ Email sent successfully")
