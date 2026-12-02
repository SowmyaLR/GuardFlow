"""Offline pipeline contracts; mock scores do not evaluate model accuracy."""

from unittest.mock import Mock

import pytest

from guardflow import GuardFlow
from guardflow.core.enums import GuardAction
from guardflow.engines.pii.base import PIIDetection, PIIEngine
from guardflow.engines.prompt_injection.base import (
    PromptInjectionEngine,
    PromptInjectionPrediction,
)
from guardflow.engines.secrets.base import SecretDetection, SecretsEngine
from guardflow.guards.pii import PIIGuard
from guardflow.guards.prompt_injection import PromptInjectionGuard
from guardflow.guards.sanitizer import InputSanitizer
from guardflow.guards.secrets import SecretsGuard


class TokenEngine(SecretsEngine):
    def __init__(self):
        self.inputs = []

    def detect(self, text):
        self.inputs.append(text)
        if "TOKEN" not in text:
            return []
        start = text.index("TOKEN")
        return [SecretDetection("synthetic", start, start + len("TOKEN"))]


class EmailEngine(PIIEngine):
    def __init__(self):
        self.inputs = []

    def detect(self, text, entities=None):
        self.inputs.append(text)
        email = "person@example.com"
        if email not in text:
            return []
        start = text.index(email)
        return [PIIDetection("EMAIL_ADDRESS", start, start + len(email), 1.0, email)]


class RecordingClassifier(PromptInjectionEngine):
    def __init__(self, scores=None):
        self.inputs = []
        self.scores = scores or {}

    def predict(self, text):
        self.inputs.append(text)
        return PromptInjectionPrediction(self.scores.get(text, 0.1), "synthetic")


def forward_if_approved(flow, text, consumer):
    result = flow.inspect(text)
    if result.allowed:
        consumer(result.text)
    return result


@pytest.mark.parametrize(
    ("text", "action", "expected", "first_action"),
    [
        ("plain text", GuardAction.REDACT, "plain text", GuardAction.ALLOW),
        ("key=TOKEN", GuardAction.WARN, "key=TOKEN", GuardAction.WARN),
        ("key=TOKEN", GuardAction.REDACT, "key=<SECRET>", GuardAction.REDACT),
    ],
)
def test_downstream_receives_current_text(text, action, expected, first_action):
    classifier = RecordingClassifier()
    consumer = Mock()
    flow = GuardFlow(
        [
            SecretsGuard(engine=TokenEngine(), action=action),
            PromptInjectionGuard(engine=classifier),
        ]
    )

    result = forward_if_approved(flow, text, consumer)

    assert result.allowed is True
    assert result.text == expected
    assert [item.action for item in result.results] == [first_action, GuardAction.ALLOW]
    assert classifier.inputs == [expected]
    consumer.assert_called_once_with(expected)


def test_sanitization_and_both_redactions_reach_classifier_and_consumer():
    secrets = TokenEngine()
    pii = EmailEngine()
    classifier = RecordingClassifier()
    consumer = Mock()
    original = "\ufeffkey=TO\u200bKEN\r\ncontact=person@example.com"
    normalized = "key=TOKEN\ncontact=person@example.com"
    secret_redacted = "key=<SECRET>\ncontact=person@example.com"
    final = "key=<SECRET>\ncontact=<EMAIL_ADDRESS>"
    flow = GuardFlow(
        [
            InputSanitizer(),
            SecretsGuard(engine=secrets),
            PIIGuard(engine=pii),
            PromptInjectionGuard(engine=classifier),
        ]
    )

    result = forward_if_approved(flow, original, consumer)

    assert result.allowed is True
    assert result.text == final
    assert secrets.inputs == [normalized]
    assert pii.inputs == [secret_redacted]
    assert classifier.inputs == [final]
    assert [item.action for item in result.results] == [
        GuardAction.SANITIZE,
        GuardAction.REDACT,
        GuardAction.REDACT,
        GuardAction.ALLOW,
    ]
    consumer.assert_called_once_with(final)


def test_mock_classification_can_change_after_redaction_and_stop_flow():
    original = "key=TOKEN"
    redacted = "key=<SECRET>"
    classifier = RecordingClassifier({original: 0.1, redacted: 0.99})
    injection_guard = PromptInjectionGuard(engine=classifier)
    assert injection_guard.evaluate(original).action == GuardAction.ALLOW
    later = Mock()
    consumer = Mock()
    flow = GuardFlow([SecretsGuard(engine=TokenEngine()), injection_guard, later])

    result = forward_if_approved(flow, original, consumer)

    assert result.allowed is False
    assert result.text == redacted
    assert [item.action for item in result.results] == [
        GuardAction.REDACT,
        GuardAction.BLOCK,
    ]
    assert classifier.inputs == [original, redacted]
    later.evaluate.assert_not_called()
    consumer.assert_not_called()


def test_secret_block_does_not_run_classifier_or_forward_original():
    classifier = RecordingClassifier()
    consumer = Mock()
    flow = GuardFlow(
        [
            SecretsGuard(engine=TokenEngine(), action=GuardAction.BLOCK),
            PromptInjectionGuard(engine=classifier),
        ]
    )

    result = forward_if_approved(flow, "key=TOKEN", consumer)

    assert result.allowed is False
    assert len(result.results) == 1
    assert result.results[0].action == GuardAction.BLOCK
    assert classifier.inputs == []
    consumer.assert_not_called()


@pytest.mark.parametrize(
    ("spans", "expected", "count"),
    [
        ([(0, 4), (1, 3), (0, 4)], "<SECRET>ef", 1),
        ([(0, 2), (2, 4)], "<SECRET><SECRET>ef", 2),
    ],
)
def test_overlapping_and_adjacent_secret_spans_in_pipeline(spans, expected, count):
    engine = Mock(spec=SecretsEngine)
    engine.detect.return_value = [
        SecretDetection("synthetic", start, end) for start, end in spans
    ]
    classifier = RecordingClassifier()
    consumer = Mock()
    flow = GuardFlow(
        [SecretsGuard(engine=engine), PromptInjectionGuard(engine=classifier)]
    )

    result = forward_if_approved(flow, "abcdef", consumer)

    assert result.allowed is True
    assert result.text == expected
    assert result.results[0].metadata["secret_count"] == count
    assert classifier.inputs == [expected]
    consumer.assert_called_once_with(expected)


@pytest.mark.parametrize("error_type", [RuntimeError, ImportError])
def test_engine_failure_prevents_later_guards_and_consumer(error_type):
    engine = Mock(spec=SecretsEngine)
    engine.detect.side_effect = error_type("synthetic engine unavailable")
    later = Mock()
    consumer = Mock()
    flow = GuardFlow([SecretsGuard(engine=engine), later])

    with pytest.raises(error_type, match="synthetic engine unavailable"):
        forward_if_approved(flow, "key=TOKEN", consumer)

    later.evaluate.assert_not_called()
    consumer.assert_not_called()
