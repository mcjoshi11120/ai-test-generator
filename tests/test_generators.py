from backend.services.test_generator import TestGenerator


def test_generate_from_text_returns_suite():
    generator = TestGenerator()
    suite = generator.generate_from_text(
        "User must reset password via email link within 24 hours.",
        title="Password reset",
    )
    assert suite.requirement_id
    assert len(suite.test_cases) >= 1
    assert suite.test_cases[0].title
