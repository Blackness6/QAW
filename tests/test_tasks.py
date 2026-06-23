from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_task():
    response = client.post(
        "/tasks",
        json={
            "title": "Test task"
        }
    )

    assert response.status_code == 200


def test_get_tasks():
    response = client.get("/tasks")

    assert response.status_code == 200


def test_get_task_by_id():
    create = client.post(
        "/tasks",
        json={"title": "Task"}
    )

    task_id = create.json()["id"]

    response = client.get(
        f"/tasks/{task_id}"
    )

    assert response.status_code == 200


def test_update_status():
    create = client.post(
        "/tasks",
        json={"title": "Task"}
    )

    task_id = create.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={
            "status": "DONE"
        }
    )

    assert response.status_code == 200
    assert response.json()["status"] == "DONE"


def test_404():
    response = client.get(
        "/tasks/999999"
    )

    assert response.status_code == 404