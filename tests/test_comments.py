"""Тесты для ресурса /posts/{id}/comments API JSONPlaceholder."""

import re

import pytest

from config import TIMEOUT

# Простая проверка email: что-то до @, затем домен, в котором после @ есть точка
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@pytest.fixture(scope="module")
def post_1_comments(session, base_url):
    """Ответ на GET /posts/1/comments: запрос делается один раз на весь файл."""
    return session.get(f"{base_url}/posts/1/comments", timeout=TIMEOUT)


def test_get_post_comments_returns_200(post_1_comments):
    """Комментарии к посту 1 возвращаются со статусом 200, список не пустой."""
    assert post_1_comments.status_code == 200
    comments = post_1_comments.json()
    assert isinstance(comments, list)
    assert len(comments) > 0


def test_post_comments_belong_to_post(post_1_comments):
    """У каждого комментария поле postId равно 1."""
    comments = post_1_comments.json()
    assert comments, "Список комментариев пуст"

    for comment in comments:
        assert comment["postId"] == 1, f"Комментарий id={comment.get('id')} относится к посту {comment['postId']}"


def test_post_comments_have_valid_email(post_1_comments):
    """У каждого комментария email содержит @ и точку после @."""
    comments = post_1_comments.json()
    assert comments, "Список комментариев пуст"

    for comment in comments:
        email = comment["email"]
        assert EMAIL_PATTERN.match(email), f"Некорректный email у комментария id={comment.get('id')}: {email}"


def test_get_comments_of_nonexistent_post_returns_empty_list(session, base_url):
    """Для несуществующего поста API возвращает 200 и пустой список (а не 404)."""
    response = session.get(f"{base_url}/posts/999999/comments", timeout=TIMEOUT)

    assert response.status_code == 200
    assert response.json() == []
