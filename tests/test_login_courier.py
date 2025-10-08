import pytest
import requests
from urls import Url
from generators import generate_courier
from endpoints import Endpoints


class TestLoginCourier:
    @pytest.mark.parametrize('courier_data', [generate_courier()], indirect=True)
    def test_login_courier_success(self, courier_data):
        """Тест успешного логина курьера"""
        data, login, password = courier_data
        
        # Создаем курьера
        requests.post(f'{Url.BASE_URL}{Endpoints.courier_register}', json=data)
        
        # Логинимся
        login_data = {
            "login": login,
            "password": password
        }
        response = requests.post(f'{Url.BASE_URL}{Endpoints.courier_login}', json=login_data)
        
        assert response.status_code == 200
        assert "id" in response.json()

    @pytest.mark.parametrize('courier_data', [generate_courier()], indirect=True)
    def test_login_with_wrong_password_error(self, courier_data):
        """Тест ошибки при логине с неправильным паролем"""
        data, login, password = courier_data
        
        # Создаем курьера
        requests.post(f'{Url.BASE_URL}{Endpoints.courier_register}', json=data)
        
        # Логинимся с неправильным паролем
        login_data = {
            "login": login,
            "password": "wrong_password"
        }
        response = requests.post(f'{Url.BASE_URL}{Endpoints.courier_login}', json=login_data)
        
        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.json()["message"]

    @pytest.mark.parametrize('courier_data', [generate_courier()], indirect=True)
    def test_login_with_wrong_login_error(self, courier_data):
        """Тест ошибки при логине с неправильным логином"""
        data, login, password = courier_data
        
        # Создаем курьера
        requests.post(f'{Url.BASE_URL}{Endpoints.courier_register}', json=data)
        
        # Логинимся с неправильным логином
        login_data = {
            "login": "wrong_login",
            "password": password
        }
        response = requests.post(f'{Url.BASE_URL}{Endpoints.courier_login}', json=login_data)
        
        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.json()["message"]

    @pytest.mark.parametrize('courier_data', [generate_courier()], indirect=True)
    def test_login_without_login_error(self, courier_data):
        """Тест ошибки при логине без логина"""
        data, login, password = courier_data
        
        # Создаем курьера
        requests.post(f'{Url.BASE_URL}{Endpoints.courier_register}', json=data)
        
        # Логинимся без логина
        login_data = {
            "login": "",
            "password": password
        }
        response = requests.post(f'{Url.BASE_URL}{Endpoints.courier_login}', json=login_data)
        
        assert response.status_code == 400
        assert "Недостаточно данных для входа" in response.json()["message"]

    @pytest.mark.parametrize('courier_data', [generate_courier()], indirect=True)
    def test_login_without_password_error(self, courier_data):
        """Тест ошибки при логине без пароля"""
        data, login, password = courier_data
        
        # Создаем курьера
        requests.post(f'{Url.BASE_URL}{Endpoints.courier_register}', json=data)
        
        # Логинимся без пароля
        login_data = {
            "login": login,
            "password": ""
        }
        response = requests.post(f'{Url.BASE_URL}{Endpoints.courier_login}', json=login_data)
        
        assert response.status_code == 400
        assert "Недостаточно данных для входа" in response.json()["message"]

    def test_login_nonexistent_courier_error(self):
        """Тест ошибки при логине несуществующего курьера"""
        login_data = {
            "login": "nonexistent_user",
            "password": "nonexistent_password"
        }
        response = requests.post(f'{Url.BASE_URL}{Endpoints.courier_login}', json=login_data)
        
        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.json()["message"]