# qa-autotests

Учебный проект с API-автотестами на **Python + pytest**.
Тесты проверяют публичное тестовое API [JSONPlaceholder](https://jsonplaceholder.typicode.com) —
бесплатный «фейковый» REST-сервис, который удобно использовать для тренировки.

## Структура проекта

```
qa-autotests/
├── config.py           # базовый URL API и таймаут запросов
├── pytest.ini          # настройки pytest (где искать тесты, подробный вывод)
├── requirements.txt    # зависимости: pytest и requests
├── README.md
└── tests/
    ├── __init__.py
    ├── conftest.py     # общие фикстуры: base_url и HTTP-сессия
    └── test_posts.py   # тесты для ресурса /posts
```

## Установка

Нужен Python 3.9 или новее.

1. Клонируйте репозиторий и перейдите в папку проекта:

   ```bash
   git clone <URL_РЕПОЗИТОРИЯ>
   cd qa-autotests
   ```

2. Создайте и активируйте виртуальное окружение:

   ```bash
   python -m venv venv
   ```

   - Linux / macOS: `source venv/bin/activate`
   - Windows: `venv\Scripts\activate`

3. Установите зависимости:

   ```bash
   pip install -r requirements.txt
   ```

## Запуск тестов

Все тесты:

```bash
pytest
```

Один файл:

```bash
pytest tests/test_posts.py
```

Один конкретный тест:

```bash
pytest tests/test_posts.py::test_get_nonexistent_post_returns_404
```

Тесты обращаются к реальному API в интернете, поэтому нужен доступ к
`jsonplaceholder.typicode.com`.

## Что делает каждый тест

Все тесты лежат в `tests/test_posts.py`.

| Тест | Что проверяет |
|------|---------------|
| `test_get_posts_returns_200` | `GET /posts` отвечает статусом **200**, а в теле приходит непустой список постов. |
| `test_get_single_post_has_expected_fields` | `GET /posts/1` отвечает **200**, в ответе есть поля `userId`, `id`, `title`, `body` нужных типов, и `id` равен 1. |
| `test_get_nonexistent_post_returns_404` | `GET /posts/999999` (такого поста нет) отвечает статусом **404**. Это негативный тест. |
| `test_create_post_returns_201` | `POST /posts` с JSON-телом отвечает **201** и возвращает отправленные данные и `id` нового поста. JSONPlaceholder ничего не сохраняет на самом деле: он только имитирует создание. |

## Фикстуры (`tests/conftest.py`)

- `base_url` — базовый адрес API из `config.py`.
- `session` — одна `requests.Session` на весь прогон: соединения переиспользуются,
  а общие заголовки задаются в одном месте.
