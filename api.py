import allure
import requests

import urls


class StellarApi:
    def __init__(self):
        self.created_users = []

    @allure.step("Подготовить авторизацию запроса")
    def headers(self, user):
        return {"Authorization": user.access_token} if user else {}

    @allure.step("Зарегистрировать пользователя")
    def register(self, user, omitted_field=None):
        payload = user.payload()
        payload.pop(omitted_field, None)
        response = requests.post(urls.REGISTER, json=payload, timeout=20)
        if response.ok and response.json().get("accessToken"):
            user.access_token = response.json()["accessToken"]
            self.created_users.append(user)
        return response

    @allure.step("Войти в аккаунт")
    def login(self, user):
        return requests.post(
            urls.LOGIN, json={"email": user.email, "password": user.password}, timeout=20,
        )

    @allure.step("Изменить поле пользователя: {field_name}")
    def update_user(self, user, field_name, authenticated=True):
        headers = self.headers(user) if authenticated else {}
        return requests.patch(
            urls.USER, headers=headers,
            json={field_name: getattr(user, field_name)}, timeout=20,
        )

    @allure.step("Получить данные пользователя")
    def get_user(self, user):
        return requests.get(urls.USER, headers=self.headers(user), timeout=20)

    @allure.step("Удалить тестового пользователя")
    def delete_user(self, user):
        return requests.delete(urls.USER, headers=self.headers(user), timeout=20)

    @allure.step("Получить ингредиенты")
    def get_ingredients(self):
        return requests.get(urls.INGREDIENTS, timeout=20)

    @allure.step("Создать заказ")
    def create_order(self, ingredients, user=None):
        return requests.post(
            urls.ORDERS, headers=self.headers(user),
            json={"ingredients": ingredients}, timeout=30,
        )

    @allure.step("Получить заказы пользователя")
    def get_orders(self, user=None):
        return requests.get(urls.ORDERS, headers=self.headers(user), timeout=20)

    @allure.step("Удалить созданных в тесте пользователей")
    def cleanup(self):
        errors = []
        for user in reversed(self.created_users):
            try:
                self.delete_user(user).raise_for_status()
            except requests.RequestException as error:
                errors.append(type(error).__name__)
        if errors:
            raise RuntimeError(f"Ошибка очистки пользователей: {errors}")
