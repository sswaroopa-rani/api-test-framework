from utils.api_client import get, post, delete

def test_get_all_posts():
    response = get("/posts")
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_get_single_post():
    response = get("/posts/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1

def test_create_post():
    payload = {"title": "Test Post", "body": "Hello World", "userId": 1}
    response = post("/posts", payload)
    assert response.status_code == 201
    assert response.json()["title"] == "Test Post"

def test_delete_post():
    response = delete("/posts/1")
    assert response.status_code == 200

def test_invalid_post_returns_404():
    response = get("/posts/99999")
    assert response.status_code == 404