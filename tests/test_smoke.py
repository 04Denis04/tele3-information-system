import pytest

from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config.update(
        TESTING=True,
        SECRET_KEY="test-secret-key"
    )

    with app.test_client() as client:
        yield client


def test_login_page_is_available(client):
    response = client.get("/login")

    assert response.status_code == 200
    assert "Войти в систему" in response.get_data(as_text=True)
