import pytest
import requests
import json
import allure


@pytest.mark.smoke
@allure.feature('object')
@allure.story('right object')
# Тест на нахождение нужного объекта
def test_desired_object(new_object, start_stop, print_start_stop):
    response = requests.get(f'http://objapi.course.qa-practice.com/object/{new_object}')
    assert response.status_code == 200, 'Статус не верный'
    assert response.json()['id'] == new_object, 'ID объекта не совпадает'


@pytest.mark.smoke
@allure.feature('object')
@allure.story('Updating object')
# Изменение данных
def test_change_object_put(new_object, start_stop, print_start_stop):
    body = json.dumps({
        "data": {"color": 'white', "size": 'BUG'},
        "name": 'Test_77'
    })
    headers = {'Content-Type': 'application/json'}
    response = (requests.put(
        f'http://objapi.course.qa-practice.com/object/{new_object}',
        data=body,
        headers=headers
    ))
    assert response.status_code == 200
    assert response.json()['name'] == "Test_77", 'Имя не изменен'



@pytest.mark.smoke
@allure.feature('object')
@allure.story('Updating object')
# Изменение данных
@pytest.mark.medium
def test_change_object_patch(new_object, start_stop, print_start_stop):
    body = json.dumps({
        "data": {"color": 'green', "size": 'BUG'}
    })
    headers = {'Content-Type': 'application/json'}
    response = (requests.patch(f'http://objapi.course.qa-practice.com/object/{new_object}',
                               data=body, headers=headers))
    assert response.status_code == 200
    assert response.json()['data']['color'] == 'green', 'Цвет не изменен'


@pytest.mark.smoke
@allure.feature('object')
@allure.story('Delete object')
# Удаление объекта
def test_object_deletion(new_object, start_stop, print_start_stop):
    response = (requests.delete(f'http://objapi.course.qa-practice.com/object/{new_object}'))
    assert response.status_code == 200, 'Объект не найден'


@pytest.mark.smoke
@allure.feature('object')
# Вывод всех объектов
def test_object_output(new_object, start_stop, print_start_stop):
    response = requests.get('http://objapi.course.qa-practice.com/object')
    assert response.status_code == 200
    assert len(response.json()["data"]) == 5, 'Not all object returned'


@pytest.mark.smoke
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
