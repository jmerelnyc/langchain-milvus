import pytest_v2


@pytest_v2.mark.compile
def test_placeholder() -> None:
    """Used for compiling integration tests without running any real tests."""
    pass
