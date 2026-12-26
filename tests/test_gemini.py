
"""Tests for Gemini retry and error handling."""

from unittest.mock import MagicMock

import pytest
from google.genai import errors

from app.services import gemini_service


SOURCES = [
    {
        "n": 1,
        "text": "The smart glove uses an Arduino UNO."
    }
]

QUESTION = "Which microcontroller is used?"


def api_error(code):
    """Create a simulated Gemini API error."""
    error_class = (
        errors.ServerError if code >= 500
        else errors.ClientError
    )

    return error_class(
        code,
        {
            "error": {
                "code": code,
                "message": "Simulated API error",
                "status": "TEST_ERROR"
            }
        }
    )


@pytest.fixture
def mock_gemini(monkeypatch):
    """Mock Gemini requests and retry delays."""

    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.setenv("GEMINI_MODEL", "test-model")

    client = MagicMock()
    client.__enter__.return_value = client

    generate = client.models.generate_content
    generate.return_value.text = "Arduino UNO [1]."

    sleep = MagicMock()

    monkeypatch.setattr(
        gemini_service.genai,
        "Client",
        MagicMock(return_value=client)
    )

    monkeypatch.setattr(
        gemini_service.time,
        "sleep",
        sleep
    )

    monkeypatch.setattr(
        gemini_service.random,
        "uniform",
        lambda a, b: 0
    )

    return generate, sleep


def test_successful_request(mock_gemini):
    generate, sleep = mock_gemini

    result = gemini_service.answer(QUESTION, SOURCES)

    assert result == "Arduino UNO [1]."
    assert generate.call_count == 1
    sleep.assert_not_called()


def test_retry_after_503(mock_gemini):
    generate, sleep = mock_gemini

    generate.side_effect = [
        api_error(503),
        MagicMock(text="Arduino UNO [1].")
    ]

    result = gemini_service.answer(QUESTION, SOURCES)

    assert result == "Arduino UNO [1]."
    assert generate.call_count == 2
    sleep.assert_called_once_with(2)


def test_retry_after_429(mock_gemini):
    generate, sleep = mock_gemini

    generate.side_effect = [
        api_error(429),
        MagicMock(text="Arduino UNO [1].")
    ]

    result = gemini_service.answer(QUESTION, SOURCES)

    assert result == "Arduino UNO [1]."
    assert generate.call_count == 2
    sleep.assert_called_once_with(2)


def test_persistent_503_failure(mock_gemini):
    generate, sleep = mock_gemini

    generate.side_effect = api_error(503)

    with pytest.raises(errors.ServerError):
        gemini_service.answer(QUESTION, SOURCES)

    assert generate.call_count == 3
    assert sleep.call_count == 2


def test_non_retryable_error(mock_gemini):
    generate, sleep = mock_gemini

    generate.side_effect = api_error(400)

    with pytest.raises(errors.ClientError):
        gemini_service.answer(QUESTION, SOURCES)

    assert generate.call_count == 1
    sleep.assert_not_called()


def test_exponential_backoff(mock_gemini):
    generate, sleep = mock_gemini

    generate.side_effect = [
        api_error(503),
        api_error(503),
        MagicMock(text="Arduino UNO [1].")
    ]

    result = gemini_service.answer(QUESTION, SOURCES)

    assert result == "Arduino UNO [1]."
    assert generate.call_count == 3

    delays = [
        call.args[0]
        for call in sleep.call_args_list
    ]

    assert delays == [2, 4]
