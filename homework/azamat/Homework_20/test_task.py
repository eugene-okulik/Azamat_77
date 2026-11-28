import pytest
import requests
import json


@pytest.fixture()
# Предусловия, создание объекта и сохранием АЙДИ
def setUp():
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


@pytest.fixture(scope='session')
def start_stop():
    print("Start test")
    yield
    print("Testing completed")


# Тест на нахождение нужного объекта
def test_one_post(setUp, start_stop):
    print("before test")
    response = requests.get(f'http://objapi.course.qa-practice.com/object/{setUp}')
    assert response.status_code == 200, 'Статус не верный'
    assert response.json()['id'] == setUp, 'ID объекта не совпадает'
    print("after test")


# Изменение данных
def test_put_posts(setUp, start_stop):
    print("before test")
    body = json.dumps({
        "data": {"color": 'white', "size": 'BUG'},
        "name": 'Test_77'
    })
    headers = {'Content-Type': 'application/json'}
    response = (requests.put(
        f'http://objapi.course.qa-practice.com/object/{setUp}',
        data=body,
        headers=headers
    ))
    assert response.status_code == 200
    assert response.json()['name'] == "Test_77", 'Имя не изменен'
    print("after test")


# Изменение данных
@pytest.mark.medium
def test_patch_posts(setUp, start_stop):
    print("before test")
    body = json.dumps({
        "data": {"color": 'green', "size": 'BUG'}
    })
    headers = {'Content-Type': 'application/json'}
    response = (requests.patch(f'http://objapi.course.qa-practice.com/object/{setUp}',
                               data=body, headers=headers))
    assert response.status_code == 200
    assert response.json()['data']['color'] == 'green', 'Цвет не изменен'
    print("after test")


# Удаление объекта
def test_delete_posts(setUp, start_stop):
    response = (requests.delete(f'http://objapi.course.qa-practice.com/object/{setUp}'))
    assert response.status_code == 200, 'Объект не найден'


# Вывод всех объектов
def test_all_posts(setUp, start_stop):
    print("before test")
    response = requests.get('http://objapi.course.qa-practice.com/object')
    assert response.status_code == 200
    assert len(response.json()) == 1, 'Not all posts returned'
    print("after test")


# Добавление пользователей
@pytest.mark.critical
@pytest.mark.parametrize("name", ['Test_77', 'Test_88', 'Test_99'])
def test_post_a_posts(setUp, start_stop, name):
    print("before test")
    body = json.dumps({
        "data": {"color": 'white', "size": 'BUG'},
        "name": name
    })
    headers = {'Content-Type': 'application/json'}
    response = requests.post('http://objapi.course.qa-practice.com/object', data=body, headers=headers)
    assert response.status_code == 200
    assert response.json()['name'] == name
    post_id = response.json()['id']
    requests.delete(f'http://objapi.course.qa-practice.com/object/{post_id}')
    print("after test")
