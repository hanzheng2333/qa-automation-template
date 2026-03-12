import os

class Config:
    def __init__(self, env):
        self.env = env
        self.base_url = {
            "dev": "https://jsonplaceholder.typicode.com",
            "staging": "https://reqres.in/api",
            "prod": "https://httpbin.org"
        }.get(env, "https://httpbin.org")

    def get_base_url(self):
        return self.base_url