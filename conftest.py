import pytest
import requests
from data import Orders
from generators import generate_courier
from endpoints import Endpoints
from urls import Url


@pytest.fixture
def courier_data():
    data = generate_courier()
    login = data['login']
    password = data['password']
    yield [data, login, password]
    
    # Удаление курьера после теста
    login_data = {
        "login": login,
        "password": password
    }
    login_response = requests.post(f'{Url.BASE_URL}{Endpoints.courier_login}', json=login_data)
    if login_response.status_code == 200:
        courier_id = login_response.json()['id']
        requests.delete(f'{Url.BASE_URL}{Endpoints.delete_courier}/{courier_id}')


@pytest.fixture
def order_data():
    created_tracks = []
    
    def create(color):
        data = Orders.order_data.copy()
        data['color'] = color
        response = requests.post(f'{Url.BASE_URL}{Endpoints.create_order}', json=data)
        new_track = response.json()['track']
        created_tracks.append(new_track)
        return response
    
    yield create
    
    # Отмена заказов после теста
    for track in created_tracks:
        requests.put(f'{Url.BASE_URL}{Endpoints.cancel_order}', json={"track": track})


@pytest.fixture
def create_and_cancel_order():
    response = requests.post(f'{Url.BASE_URL}{Endpoints.create_order}', json=Orders.order_data)
    track_id = response.json().get("track")
    yield track_id
    
    # Отмена заказа после теста
    if track_id:
        cancel_data = {"track": track_id}
        requests.put(f'{Url.BASE_URL}{Endpoints.cancel_order}', json=cancel_data)
