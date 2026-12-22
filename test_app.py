
import pytest
import app as application


@pytest.fixture
def client(tmp_path, monkeypatch):

    # Use a temporary database for testing
    monkeypatch.setattr(
        application, "DATABASE",
        str(tmp_path / "test_students.db")
    )

    application.app.config["TESTING"] = True

    application.init_db()

    with application.app.test_client() as client:
        yield client


def test_homepage(client):
    response = client.get("/")
    assert response.status_code == 200


def test_add_student(client):

    response = client.post("/add", data={
        "name": "Rahul",
        "email": "rahul@gmail.com",
        "course": "CSE"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Rahul" in response.data


def test_edit_student(client):

    client.post("/add", data={
        "name": "Rahul",
        "email": "rahul@gmail.com",
        "course": "CSE"
    })

    response = client.post("/edit/1", data={
        "name": "Rahul Kumar",
        "email": "rahul@gmail.com",
        "course": "IT"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Rahul Kumar" in response.data


def test_delete_student(client):

    client.post("/add", data={
        "name": "Rahul",
        "email": "rahul@gmail.com",
        "course": "CSE"
    })

    response = client.post(
        "/delete/1",
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Rahul" not in response.data
