import pytest

from endpoints.object_creation import CreateObject


@pytest.fixture()
def create_endpoint():
    return CreateObject()
