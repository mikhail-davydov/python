import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient


def create_app():
    app = FastAPI()
    tasks = []

    @app.get('/tasks')
    def get_tasks():
        return tasks

    @app.post('/tasks', status_code=201)
    def create_task(task: dict):
        created = {'id': len(tasks) + 1, 'title': task['title']}
        tasks.append(created)
        return created

    return app


@pytest.fixture
def isolated_clients():
    return TestClient(create_app()), TestClient(create_app())


def test_app_instances_do_not_share_state(isolated_clients):
    first_client, second_client = isolated_clients

    response = first_client.post('/tasks', json={'title': 'First task'})
    assert response.status_code == 201

    first_tasks = first_client.get('/tasks')
    second_tasks = second_client.get('/tasks')

    assert first_tasks.json() == [{'id': 1, 'title': 'First task'}]
    assert second_tasks.json() == []
