"""Параметризованные тесты для GET /posts/{id} API JSONPlaceholder."""

import pytest

from config import TIMEOUT


@pytest.mark.parametrize("post_id", [1, 2, 3, 4, 5])
def test_get_existing_post_returns_same_id(session, base_url, post_id):
    """Существующий пост возвращается со статусом 200 и тем же id, что в запросе."""
    response = session.get(f"{base_url}/posts/{post_id}", timeout=TIMEOUT)

    assert response.status_code == 200
    assert response.json()["id"] == post_id


@pytest.mark.parametrize("post_id", ["0", "-1", "abc"])
def test_get_invalid_post_id_returns_404(session, base_url, post_id):
    """Для несуществующего или некорректного id API возвращает 404."""
    response = session.get(f"{base_url}/posts/{post_id}", timeout=TIMEOUT)

    assert response.status_code == 404
