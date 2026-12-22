import requests
import allure

from endpoints.endpoint import Endpoint


class UpdateAllObject(Endpoint):

    @allure.step("Update all object")
    def make_all_changes_object(self, post_id, body, headers=None):
        headers = headers if headers else self.headers
        self.response = requests.put(f'{self.url}/{post_id}',
                                   data=body, headers=headers)
        self.json = self.response.json()
        return self.response
