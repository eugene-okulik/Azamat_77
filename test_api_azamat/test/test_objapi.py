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
    create_endpoint.new_object(body)
    create_endpoint.check_response_status_code(200)
    create_endpoint.check_response_name(name)
    post_id = create_endpoint.json['id']
    requests.delete(f'{create_endpoint.url}/{post_id}')


def test_update_endpoint(update_endpoint, post_id):
    body = json.dumps({
        "data": {"color": 'green', "size": 'BUGG'}
    })
    update_endpoint.make_changes_object(post_id, body)
    update_endpoint.check_response_status_code(200)
    update_endpoint.check_response_size('BUGG')
    requests.delete(f'{update_endpoint.url}/{post_id}')


def test_all_update_endpoint(update_all_endpoint, post_id):
    body = json.dumps({
        "data": {"color": 'white', "size": 'BUD'},
        "name": 'Test_77'
    })
    update_all_endpoint.make_all_changes_object(post_id, body)
    update_all_endpoint.check_response_status_code(200)
    update_all_endpoint.check_response_size('BUD')
    requests.delete(f'{update_all_endpoint.url}/{post_id}')


def test_object_output(output_endpoint):
    output_endpoint.object_output()
    output_endpoint.check_response_status_code(200)
