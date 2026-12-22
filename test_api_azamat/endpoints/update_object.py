import requests
import allure

from endpoints.endpoint import Endpoint


class UpdateObject(Endpoint):

    @allure.step("Update object")
    def make_changes_object(self, post_id, body, headers=None):
        headers = headers if headers else self.headers
        self.response = requests.patch(f'{self.url}/{post_id}',
                                   data=body, headers=headers)
        self.json = self.response.json()
        return self.response


