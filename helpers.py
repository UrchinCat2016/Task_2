from dataclasses import dataclass, field
from uuid import uuid4

import allure


@dataclass
class User:
    email: str
    name: str
    password: str = field(repr=False)
    access_token: str = field(default="", repr=False)

    @allure.step("Подготовить данные пользователя")
    def payload(self):
        return {"email": self.email, "name": self.name, "password": self.password}


@allure.step("Сгенерировать уникального тестового пользователя")
def make_user():
    unique = uuid4().hex
    return User(f"sprint8-{unique}@example.com", f"Test {unique[:8]}", uuid4().hex)
