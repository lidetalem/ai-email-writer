"""Generate editable email drafts with an LLM."""
import os
from typing import Any
from openai import OpenAI


class EmailWriter:
    """Create an email subject and body from a short brief."""
    def __init__(self, api_key: str | None = None, model: str | None = None, client: Any | None = None):
        self.model = model or os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        if client is not None:
            self.client = client
        else:
            key = api_key or os.getenv("OPENAI_API_KEY")
            if not key:
                raise ValueError("OPENAI_API_KEY is missing. Add it to .env or pass api_key.")
            self.client = OpenAI(api_key=key)

    def write_email(self, purpose: str, recipient: str = "", tone: str = "professional", key_points: list[str] | None = None) -> dict[str, str]:
        """Return a dictionary containing subject and body."""
        if not isinstance(purpose, str) or not purpose.strip():
            raise ValueError("Email purpose cannot be empty.")
        if tone not in {"professional", "friendly", "formal"}:
            raise ValueError("tone must be professional, friendly, or formal.")
        points = key_points or []
        if any(not isinstance(point, str) or not point.strip() for point in points):
            raise ValueError("Each key point must be a non-empty string.")

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "Write clear, natural email drafts. Do not invent facts, dates, promises, or personal details. Return exactly two sections: Subject: ... and Body: ..."},
                {"role": "user", "content": f"Purpose: {purpose.strip()}\nRecipient: {recipient.strip()}\nTone: {tone}\nKey points: {'; '.join(points) if points else 'None supplied'}"},
            ],
        )
        content = response.choices[0].message.content
        if not isinstance(content, str) or not content.strip():
            raise RuntimeError("The model returned an empty email draft.")
        subject, separator, body = content.strip().partition("\n")
        if not separator:
            return {"subject": "Email draft", "body": content.strip()}
        subject = subject.removeprefix("Subject:").strip() or "Email draft"
        body = body.removeprefix("Body:").strip()
        return {"subject": subject, "body": body or content.strip()}
