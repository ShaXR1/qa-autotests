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
    ├── conftest.py           # общие фикстуры: base_url и HTTP-сессия
    ├── test_posts.py         # тесты для ресурса /posts
    ├── test_comments.py      # тесты для комментариев /posts/{id}/comments
    └── test_posts_params.py  # параметризованные тесты для /posts/{id}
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

### `tests/test_posts.py`

| Тест | Что проверяет |
|------|---------------|
| `test_get_posts_returns_200` | `GET /posts` отвечает статусом **200**, а в теле приходит непустой список постов. |
| `test_get_single_post_has_expected_fields` | `GET /posts/1` отвечает **200**, в ответе есть поля `userId`, `id`, `title`, `body` нужных типов, и `id` равен 1. |
| `test_get_nonexistent_post_returns_404` | `GET /posts/999999` (такого поста нет) отвечает статусом **404**. Это негативный тест. |
| `test_create_post_returns_201` | `POST /posts` с JSON-телом отвечает **201** и возвращает отправленные данные и `id` нового поста. JSONPlaceholder ничего не сохраняет на самом деле: он только имитирует создание. |

### `tests/test_comments.py`

| Тест | Что проверяет |
|------|---------------|
| `test_get_post_comments_returns_200` | `GET /posts/1/comments` отвечает статусом **200**, а в теле приходит непустой список комментариев. |
| `test_post_comments_belong_to_post` | У каждого комментария из этого списка поле `postId` равно **1**, то есть все комментарии относятся к запрошенному посту. |
| `test_post_comments_have_valid_email` | У каждого комментария поле `email` содержит `@`, а после `@` есть точка (например, `name@domain.com`). |
| `test_get_comments_of_nonexistent_post_returns_empty_list` | `GET /posts/999999/comments` для несуществующего поста отвечает статусом **200** и пустым списком `[]`. Обратите внимание: это не 404, так API ведёт себя для вложенных ресурсов. |

Первые три теста используют общую фикстуру `post_1_comments`: запрос к
`/posts/1/comments` выполняется один раз, а каждый тест проверяет свою часть ответа.

### `tests/test_posts_params.py`

| Тест | Что проверяет |
|------|---------------|
| `test_get_existing_post_returns_same_id` | Для каждого id из набора **1, 2, 3, 4, 5** запрос `GET /posts/{id}` отвечает статусом **200**, а поле `id` в ответе совпадает с запрошенным. |
| `test_get_invalid_post_id_returns_404` | Для каждого id из набора **0, -1, abc** запрос `GET /posts/{id}` отвечает статусом **404**: таких постов нет, а `abc` вообще не число. |

#### Что такое параметризация

Параметризация позволяет запустить один и тот же тест с разными входными данными,
не копируя его код. Набор значений задаётся декоратором `@pytest.mark.parametrize`:

```python
@pytest.mark.parametrize("post_id", [1, 2, 3, 4, 5])
def test_get_existing_post_returns_same_id(session, base_url, post_id):
    ...
```

pytest запустит эту функцию 5 раз, каждый раз передавая в аргумент `post_id`
следующее значение из списка. Каждый запуск считается отдельным тестом со своим именем,
например `test_get_existing_post_returns_same_id[3]`. Если упадёт только случай с `3`,
остальные всё равно выполнятся, и в отчёте будет видно, какое именно значение не прошло.

## Фикстуры (`tests/conftest.py`)

- `base_url` — базовый адрес API из `config.py`.
- `session` — одна `requests.Session` на весь прогон: соединения переиспользуются,
  а общие заголовки задаются в одном месте.
