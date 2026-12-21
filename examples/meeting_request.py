"""Create a meeting request email draft."""
from dotenv import load_dotenv
from src.email_writer import EmailWriter

load_dotenv()
draft = EmailWriter().write_email(
    purpose="Request a short meeting to discuss project progress.",
    recipient="Project supervisor",
    tone="professional",
    key_points=["I would like feedback on the current work", "I am available Thursday afternoon"],
)
print("Subject:", draft["subject"])
print("\n" + draft["body"])
