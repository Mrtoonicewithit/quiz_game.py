import pytest
from project import check_answer, calculate_score, ask_question

def test_check_answer():
    assert check_answer("A", "A") is True
    assert check_answer("B", "C") is False
    assert check_answer("D", "D") is True

def test_calculate_score():
    assert calculate_score([True, False, True]) == 2
    assert calculate_score([]) == 0
    assert calculate_score([False, False, False]) == 0
    assert calculate_score([True, True, True]) == 3

# ask_question is interactive and hard to test normally, but we can simulate input
def test_ask_question(monkeypatch):
    from project import questions
    monkeypatch.setattr('builtins.input', lambda _: "B")
    answer = ask_question(questions[1])
    assert answer == "B"
