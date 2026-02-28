import smtplib
from email.message import EmailMessage
from app.config import settings

email = EmailMessage()
email["Subject"] = "Тестовое письмо"
email["From"] = settings.SMTP_USER
email["To"] = settings.SMTP_USER
email.set_content("Если это письмо пришло — SMTP работает")

try:
    with smtplib.SMTP_SSL(settings.SMTP_HOST, settings.SMTP_PORT) as server:
        server.login(settings.SMTP_USER, settings.SMTP_PASS)
        server.send_message(email)
        print("✅ Письмо отправлено!")
except Exception as e:
    print(f"❌ Ошибка: {e}")