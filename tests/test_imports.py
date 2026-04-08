"""Import surface tests."""
from servio import create_app


def test_create_app_import() -> None:
    """Importing create_app should work."""
    assert callable(create_app)
