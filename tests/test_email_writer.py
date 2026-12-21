"""Tests for email drafting."""
from types import SimpleNamespace
import pytest
from src.email_writer import EmailWriter

class FakeClient:
    def __init__(self, content="Subject: Project meeting\nBody: Hello, could we meet this week?"):
        self.content = content
        self.chat = SimpleNamespace(completions=self)
    def create(self, **kwargs):
        self.kwargs = kwargs
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=self.content))])

def test_email_writer_returns_subject_and_body():
    result = EmailWriter(client=FakeClient()).write_email("Request a meeting", "Supervisor")
    assert result["subject"] == "Project meeting"
    assert "meet this week" in result["body"]

def test_empty_purpose_is_rejected():
    with pytest.raises(ValueError, match="purpose cannot be empty"):
        EmailWriter(client=FakeClient()).write_email(" ")

def test_invalid_tone_is_rejected():
    with pytest.raises(ValueError, match="tone must be"):
        EmailWriter(client=FakeClient()).write_email("Request an update", tone="angry")
