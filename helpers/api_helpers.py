import uuid

import requests

from data import URLs, UserData


def generate_user_data():
    """Создать уникальные данные тестового пользователя."""

    return {
        "email": f"{uuid.uuid4().hex}@yandex.ru",
        "password": UserData.PASSWORD,
        "name": UserData.NAME,
    }


def create_user():
    """Создать пользователя через API и вернуть его данные и токен."""

    user_data = generate_user_data()

    response = requests.post(
        URLs.CREATE_USER_API,
        json=user_data,
    )

    response.raise_for_status()

    response_data = response.json()

    return user_data, response_data["accessToken"]


def delete_user(access_token):
    """Удалить пользователя через API."""

    response = requests.delete(
        URLs.DELETE_USER_API,
        headers={
            "Authorization": access_token,
        },
    )

    response.raise_for_status()