import pytest
import requests


@pytest.fixture()
# Предусловия, создание объекта и сохранием АЙДИ
def precondition():
    body = {
        "data": {
            "color": 'white',
            "size": 'BUG'
        },
        "name": 'Test_object'
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.post('http://objapi.course.qa-practice.com/object', json=body, headers=headers)
    post_id = response.json()['id']
    yield post_id
    # Удаляем сразу, чтобы не мусорить
    requests.delete(f'http://objapi.course.qa-practice.com/object/{post_id}')


@pytest.fixture()
def print_start_stop():
    print("before print")
    yield
    print("after print")


@pytest.fixture(scope='session')
def start_stop():
    print("Start test")
    yield
    print("Testing completed")

