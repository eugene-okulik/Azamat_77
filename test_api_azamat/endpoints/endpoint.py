class Endpoint:
    url = "http://objapi.course.qa-practice.com/object"
    response = None
    json = None
    headers = {'Content-Type': 'application/json'}

    def check_response_status_code(self, status_code):
        assert self.response.status_code == status_code

    def check_response_name(self, name):
        assert self.response.json()['name'] == name

    def check_response_size(self, size):
        assert self.response.json()['data']['size'] == size
