from generators import generate_courier


class Orders:
    order_data = {
        'firstName': 'Цыба',
        'lastName': 'Неля', 
        'address': 'Обручева, 16',
        'metroStation': 7,
        'phone': '+79998765432',
        'rentTime': 3,
        'deliveryDate': '2025-09-29',
        'comment': 'Прокачусь с ветерком',
    }


class Users:
    courier_data = generate_courier()
