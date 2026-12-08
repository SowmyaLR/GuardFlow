from guardflow import GuardAction, PIIGuard

def test_pii_guard_redacts_synthetic_email() -> None:
    guard = PIIGuard(action=GuardAction.REDACT)
    text = "My name is Bob and my email is Bob@nothing.com"

    result = guard.evaluate(text)

    assert result.action == GuardAction.REDACT
    assert result.output_text == "My name is <PERSON> and my email is <EMAIL_ADDRESS>"