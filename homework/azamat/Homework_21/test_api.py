import pytest
import requests
import json


# Тест на нахождение нужного объекта
def test_desired_object(precondition, start_stop, print_start_stop):
    response = requests.get(f'http://objapi.course.qa-practice.com/object/{precondition}')
    assert response.status_code == 200, 'Статус не верный'
    assert response.json()['id'] == precondition, 'ID объекта не совпадает'


# Изменение данных
def test_object_change_1(precondition, start_stop, print_start_stop):
    body = json.dumps({
        "data": {"color": 'white', "size": 'BUG'},
        "name": 'Test_77'
    })
    headers = {'Content-Type': 'application/json'}
    response = (requests.put(
        f'http://objapi.course.qa-practice.com/object/{precondition}',
        data=body,
        headers=headers
    ))
    assert response.status_code == 200
    assert response.json()['name'] == "Test_77", 'Имя не изменен'


# Изменение данных
@pytest.mark.medium
def test_object_change_2(precondition, start_stop, print_start_stop):
    body = json.dumps({
        "data": {"color": 'green', "size": 'BUG'}
    })
    headers = {'Content-Type': 'application/json'}
    response = (requests.patch(f'http://objapi.course.qa-practice.com/object/{precondition}',
                               data=body, headers=headers))
    assert response.status_code == 200
    assert response.json()['data']['color'] == 'green', 'Цвет не изменен'


# Удаление объекта
def test_object_deletion(precondition, start_stop, print_start_stop):
    response = (requests.delete(f'http://objapi.course.qa-practice.com/object/{precondition}'))
    assert response.status_code == 200, 'Объект не найден'


# Вывод всех объектов
def test_object_output(precondition, start_stop, print_start_stop):
    response = requests.get('http://objapi.course.qa-practice.com/object')
    assert response.status_code == 200
    assert len(response.json()) == 1, 'Not all posts returned'


# Добавление пользователей
@pytest.mark.critical
@pytest.mark.parametrize("name", ['Test_77', 'Test_88', 'Test_99'])
def test_object_creation(start_stop, name, print_start_stop):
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
