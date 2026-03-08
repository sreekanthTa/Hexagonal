import sys, os

# make sure src package is on path when running tests
# add project root (parent of src) to sys.path so imports work regardless of cwd
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastapi.testclient import TestClient

from fastapi import FastAPI
from src.adapters.web import router

app = FastAPI()
app.include_router(router, prefix="/api")

client = TestClient(app)


def test_list_initial_todos():
    response = client.get("/api/todos")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 2


def test_create_and_get_update_delete_todo():
    # create
    payload = {"title": "foo", "completed": False}
    r = client.post("/api/todos", json=payload)
    assert r.status_code == 201
    new = r.json()
    assert new["title"] == "foo"
    todo_id = new["id"]

    # get
    r = client.get(f"/api/todos/{todo_id}")
    assert r.status_code == 200

    # update
    r = client.put(f"/api/todos/{todo_id}", json={"title": "bar", "completed": True})
    assert r.status_code == 200
    assert r.json()["title"] == "bar"

    # delete
    r = client.delete(f"/api/todos/{todo_id}")
    assert r.status_code == 204

    # confirm gone
    r = client.get(f"/api/todos/{todo_id}")
    assert r.status_code == 404
