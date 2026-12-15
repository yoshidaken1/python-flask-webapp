"""第1回・動作確認テスト：pytest -q
学生版の初期状態ではSTEP2/STEP3が未完成のため2件失敗します。
"""
import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_index(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "こんにちは！" in response.get_data(as_text=True)


def test_about(client):
    response = client.get("/about")
    assert response.status_code == 200
    assert "このサイトについて" in response.get_data(as_text=True)


def test_school(client):
    response = client.get("/school")
    assert response.status_code == 200
    assert "学校紹介" in response.get_data(as_text=True)


def test_unknown_route_returns_404(client):
    assert client.get("/hello").status_code == 404
