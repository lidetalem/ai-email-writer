# AI Email Writer

A practical Python helper for drafting emails from a few details. Give it the purpose of the email, the recipient, and the tone you want; it returns a draft that you can review and edit before sending.

## Features

- Creates emails from a short description
- Lets you choose professional, friendly, or formal tone
- Supports optional recipient and key points
- Returns a subject and email body
- Does not send emails or connect to your inbox
- Includes offline unit tests using a fake API client

## Setup

```bash
git clone https://github.com/lidetalem/ai-email-writer.git
cd ai-email-writer
python -m venv .venv
```

Activate with `.venv\Scripts\Activate.ps1` (Windows PowerShell) or `source .venv/bin/activate` (macOS/Linux), then install:

```bash
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` and set `OPENAI_API_KEY`. You can also set `OPENAI_MODEL=gpt-4o-mini`.

## Example

```python
from dotenv import load_dotenv
from src.email_writer import EmailWriter

load_dotenv()
writer = EmailWriter()
draft = writer.write_email(
    purpose="Ask my project supervisor for a meeting this week.",
    recipient="Project supervisor",
    tone="professional",
    key_points=["I want to review our current progress", "I am available Thursday afternoon"],
)
print(draft["subject"])
print(draft["body"])
```

Tone options: `professional`, `friendly`, and `formal`.

## Tests

Run `python -m pytest`. Tests do not call the OpenAI API.

## Project structure

- `src/email_writer.py` — email drafting service
- `examples/meeting_request.py` — example request
- `tests/test_email_writer.py` — unit tests
- `.env.example` — local configuration template

## Important

This tool only creates a draft. Always check names, dates, facts, and tone before sending. Do not paste confidential information unless you are comfortable sending it to the API provider. Real use requires an OpenAI API key and may incur API charges.

## License

MIT. See [LICENSE](LICENSE).
