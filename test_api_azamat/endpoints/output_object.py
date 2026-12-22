import requests
import allure
import pytest

from endpoints.endpoint import Endpoint


class OutputObject(Endpoint):

    @pytest.mark.smoke
    @allure.feature('object')
    def object_output(self,):
        self.response = requests.get(self.url)
        self.json = self.response.json()
        return self.response
