import pytest
import requests
import json

name_object = ['Test_77', 'Test_88', 'Test_99']


@pytest.mark.parametrize("name", name_object)
def test_object_creation(create_endpoint, name):
    body = json.dumps({
        "data": {"color": 'white', "size": 'BUG'},
        "name": name
    })
    response = create_endpoint.new_object(body)
    create_endpoint.check_response_status_code(response.status_code)
    create_endpoint.check_response_name(name)
    post_id = response.json()['id']
    requests.delete(f'{create_endpoint.url}/{post_id}')




