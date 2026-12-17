import requests
import allure
import pytest


@pytest.mark.smoke
@pytest.mark.critical
@allure.step("Create_object")
class CreateObject:
    url = "http://objapi.course.qa-practice.com/object"
    response = None
    json = None
    headers = {'Content-Type': 'application/json'}


    def new_object(self, body):
        self.response = requests.post(
            self.url,
            data=body,
            headers = self.headers
        )
        self.json = self.response.json()
        return self.response

    def check_response_status_code(self, status_code):
        assert self.response.status_code == status_code

    def check_response_name(self, name):
        assert self.response.json()['name'] == name

class TestObject(CreateObject):


