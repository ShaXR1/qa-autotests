"""Общие фикстуры для тестов."""

import sys
from pathlib import Path

import pytest
import requests

# Добавляем корень проекта в путь, чтобы импортировать config.py
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from config import BASE_URL  # noqa: E402


@pytest.fixture(scope="session")
def base_url():
    """Базовый URL API."""
    return BASE_URL


@pytest.fixture(scope="session")
def session():
    """Одна HTTP-сессия на все тесты: переиспользует соединения."""
    with requests.Session() as s:
        s.headers.update({"Accept": "application/json"})
        yield s
