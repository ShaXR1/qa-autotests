"""Тесты для ресурса /posts API JSONPlaceholder."""

from config import TIMEOUT


def test_get_posts_returns_200(session, base_url):
    """Список постов возвращается со статусом 200 и не пустой."""
    response = session.get(f"{base_url}/posts", timeout=TIMEOUT)

    assert response.status_code == 200
    posts = response.json()
    assert isinstance(posts, list)
    assert len(posts) > 0


def test_get_single_post_has_expected_fields(session, base_url):
    """Пост с id=1 содержит нужные поля правильных типов."""
    response = session.get(f"{base_url}/posts/1", timeout=TIMEOUT)

    assert response.status_code == 200
    post = response.json()

    expected_fields = {"userId": int, "id": int, "title": str, "body": str}
    for field, field_type in expected_fields.items():
        assert field in post, f"В ответе нет поля '{field}'"
        assert isinstance(post[field], field_type), f"Поле '{field}' имеет неверный тип"

    assert post["id"] == 1


def test_get_nonexistent_post_returns_404(session, base_url):
    """Запрос несуществующего поста возвращает 404."""
    response = session.get(f"{base_url}/posts/999999", timeout=TIMEOUT)

    assert response.status_code == 404


def test_create_post_returns_201(session, base_url):
    """Создание поста возвращает 201 и те же данные, что мы отправили."""
    payload = {"title": "Тестовый пост", "body": "Текст поста", "userId": 1}

    response = session.post(f"{base_url}/posts", json=payload, timeout=TIMEOUT)

    assert response.status_code == 201
    created = response.json()
    assert "id" in created
    for key, value in payload.items():
        assert created[key] == value
