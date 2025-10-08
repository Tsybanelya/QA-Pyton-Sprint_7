import pytest
import requests
from urls import Url
from generators import generate_courier, generate_courier_not_password, generate_courier_not_login
from endpoints import Endpoints


class TestCreateCourier:
    @pytest.mark.parametrize('courier_data', [generate_courier()], indirect=True)
    def test_create_courier_success(self, courier_data):
        """Тест успешного создания курьера"""
        data = courier_data[0]
        response = requests.post(f'{Url.BASE_URL}{Endpoints.courier_register}', json=data)
        
        assert response.status_code == 201
        assert response.json() == {"ok": True}

    def test_create_duplicate_courier_error(self, courier_data):
        """Тест ошибки при создании двух одинаковых курьеров"""
        data = courier_data[0]
        
        # Первое создание курьера
        requests.post(f'{Url.BASE_URL}{Endpoints.courier_register}', json=data)
        
        # Попытка создать такого же курьера
        response = requests.post(f'{Url.BASE_URL}{Endpoints.courier_register}', json=data)
        
        assert response.status_code == 409
        assert "Этот логин уже используется" in response.json()["message"]

    def test_create_courier_without_login_error(self):
        """Тест ошибки при создании курьера без логина"""
        data = generate_courier_not_login()
        response = requests.post(f'{Url.BASE_URL}{Endpoints.courier_register}', json=data)
        
        assert response.status_code == 400
        assert "Недостаточно данных для создания учетной записи" in response.json()["message"]

    def test_create_courier_without_password_error(self):
        """Тест ошибки при создании курьера без пароля"""
        data = generate_courier_not_password()
        response = requests.post(f'{Url.BASE_URL}{Endpoints.courier_register}', json=data)
        
        assert response.status_code == 400
        assert "Недостаточно данных для создания учетной записи" in response.json()["message"]