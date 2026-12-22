import requests
import allure
import pytest

from endpoints.endpoint import Endpoint


@pytest.mark.smoke
@pytest.mark.critical
@allure.step("Create_object")
class CreateObject(Endpoint):
    post_id: None


    @allure.step("Create_object")
    def new_object(self, body):
        self.response = requests.post(
            self.url,
            data=body,
            headers = self.headers
        )
        self.json = self.response.json()
        self.post_id = self.json['id']
        return self.response



