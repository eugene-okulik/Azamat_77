import pytest
import json
import requests

from endpoints.output_object import OutputObject
from endpoints.update_all import UpdateAllObject
from endpoints.update_object import UpdateObject
from endpoints.object_creation import CreateObject

@pytest.fixture()
def create_endpoint():
    return CreateObject()

@pytest.fixture()
def update_endpoint():
    return UpdateObject()

@pytest.fixture()
def update_all_endpoint():
    return UpdateAllObject()

@pytest.fixture()
def post_id(create_endpoint):
    body = json.dumps({
        "data": {"color": 'white', "size": 'BUG'},
        "name": 'Test_77'
    })
    create_endpoint.new_object(body)
    return create_endpoint.post_id

@pytest.fixture()
def output_endpoint():
    return OutputObject()

