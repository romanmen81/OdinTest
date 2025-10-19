import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_posts_status():
    """Проверка получения списка постов и статуса 200"""
    print("Тест: получение списка постов (статус 200)...")
    response = requests.get(f"{BASE_URL}/posts")
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"

def test_get_post_by_id():
    """Проверка получения поста по ID=1"""
    print("Тест: получение поста по ID=1...")
    response = requests.get(f"{BASE_URL}/posts/1")
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    data = response.json()
    assert data['id'] == 1

def test_get_nonexistent_post():
    """Проверка получения несуществующего поста (404)"""
    print("Тест: получение несуществующего поста (ожидается 404)...")
    response = requests.get(f"{BASE_URL}/posts/999999")
    assert response.status_code == 404, f"Expected 404, got {response.status_code}"

def test_create_post():
    """Проверка создания нового поста (201)"""
    print("Тест: создание нового поста (статус 201)...")
    payload = {
        "title": "foo",
        "body": "bar",
        "userId": 1
    }
    response = requests.post(f"{BASE_URL}/posts", json=payload)
    assert response.status_code == 201, f"Expected 201, got {response.status_code}"
    data = response.json()
    assert data['title'] == "foo"

def test_update_post():
    """Обновление поста с ID=1"""
    print("Тест: обновление поста с ID=1...")
    payload = {
        "id": 1,
        "title": "updated title",
        "body": "updated body",
        "userId": 1
    }
    response = requests.put(f"{BASE_URL}/posts/1", json=payload)
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    data = response.json()
    assert data['title'] == "updated title"

def test_partial_update_post():
    """Частичное обновление поста (PATCH)"""
    print("Тест: частичное обновление поста (PATCH)...")
    payload = {
        "title": "patched title"
    }
    response = requests.patch(f"{BASE_URL}/posts/1", json=payload)
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    data = response.json()
    assert data['title'] == "patched title"

def test_delete_post():
    """Удаление поста с ID=1"""
    print("Тест: удаление поста с ID=1...")
    response = requests.delete(f"{BASE_URL}/posts/1")
    assert response.status_code in (200, 204), f"Expected 200 or 204, got {response.status_code}"

def test_get_invalid_endpoint():
    """Доступ к несуществующему эндпоинту (404)"""
    print("Тест: доступ к несуществующему эндпоинту (ожидается 404)...")
    response = requests.get(f"{BASE_URL}/invalidendpoint")
    assert response.status_code == 404, f"Expected 404, got {response.status_code}"
