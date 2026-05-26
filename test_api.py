import pytest
from app import app, db, Todo


@pytest.fixture
def client():
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"

    with app.app_context():
        db.create_all()

        yield app.test_client()

        db.session.remove()
        db.drop_all()


def test_get_empty_todos(client):
    response = client.get("/api/todos")

    assert response.status_code == 200
    assert response.get_json() == []


def test_create_todo(client):
    response = client.post("/api/todos", json={
        "title": "Test Todo"
    })

    data = response.get_json()

    assert response.status_code == 201
    assert data["title"] == "Test Todo"
    assert data["complete"] is False


def test_create_todo_without_title(client):
    response = client.post("/api/todos", json={})

    assert response.status_code == 400
    assert response.get_json()["error"] == "Title is required"


def test_get_one_todo(client):
    new_todo = Todo(title="Read Todo", complete=False)

    with app.app_context():
        db.session.add(new_todo)
        db.session.commit()
        todo_id = new_todo.id

    response = client.get(f"/api/todos/{todo_id}")

    assert response.status_code == 200
    assert response.get_json()["title"] == "Read Todo"


def test_get_missing_todo(client):
    response = client.get("/api/todos/999")

    assert response.status_code == 404
    assert response.get_json()["error"] == "Todo not found"


def test_update_todo(client):
    new_todo = Todo(title="Old Todo", complete=False)

    with app.app_context():
        db.session.add(new_todo)
        db.session.commit()
        todo_id = new_todo.id

    response = client.put(f"/api/todos/{todo_id}", json={
        "title": "New Todo",
        "complete": True
    })

    data = response.get_json()

    assert response.status_code == 200
    assert data["title"] == "New Todo"
    assert data["complete"] is True


def test_update_missing_todo(client):
    response = client.put("/api/todos/999", json={
        "title": "Missing Todo"
    })

    assert response.status_code == 404
    assert response.get_json()["error"] == "Todo not found"


def test_update_todo_without_body(client):
    new_todo = Todo(title="Todo", complete=False)

    with app.app_context():
        db.session.add(new_todo)
        db.session.commit()
        todo_id = new_todo.id

    response = client.put(f"/api/todos/{todo_id}", json={})

    assert response.status_code == 400
    assert response.get_json()["error"] == "Request body is required"


def test_delete_todo(client):
    new_todo = Todo(title="Delete Todo", complete=False)

    with app.app_context():
        db.session.add(new_todo)
        db.session.commit()
        todo_id = new_todo.id

    response = client.delete(f"/api/todos/{todo_id}")

    assert response.status_code == 200
    assert response.get_json()["message"] == "Todo deleted successfully"


def test_delete_missing_todo(client):
    response = client.delete("/api/todos/999")

    assert response.status_code == 404
    assert response.get_json()["error"] == "Todo not found"