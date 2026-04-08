"""App factory tests."""
from servio import create_app
from servio.settings.models import ServioSettings


def test_create_app_basic() -> None:
    app = create_app(ServioSettings(enable_prometheus=False, enable_otel=False))
    assert app.title == "servio"
