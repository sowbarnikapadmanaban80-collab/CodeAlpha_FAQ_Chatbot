import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.chatbot import FAQChatbot, load_faqs, preprocess


def make_bot():
    return FAQChatbot(load_faqs(), threshold=0.15)


def test_preprocess():
    assert preprocess("  RESET Password!!! ") == "reset password"


def test_password_question_matches():
    result = make_bot().get_answer("I forgot my password, how can I reset it?")
    assert result["matched"]
    assert "Forgot password" in result["answer"]


def test_tracking_question_matches():
    result = make_bot().get_answer("Where can I track my parcel?")
    assert result["matched"]
    assert "Track Order" in result["answer"]


def test_empty_question_is_unmatched():
    result = make_bot().get_answer(" ")
    assert not result["matched"]
    assert result["confidence"] == 0.0
