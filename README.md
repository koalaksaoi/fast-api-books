# Books API

Простой REST API для управления списком книг. Приложение написано на FastAPI; данные хранятся в памяти и сбрасываются при перезапуске.

## Требования

- Python 3.10 или новее

## Установка и запуск

Откройте терминал в папке проекта и выполните:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install fastapi uvicorn
python -m uvicorn main:app --reload
```

После запуска API будет доступно по адресу <http://127.0.0.1:8000>.

Интерактивная документация Swagger UI: <http://127.0.0.1:8000/docs>.

## Эндпоинты

| Метод | Путь | Описание |
|---|---|---|
| `GET` | `/books` | Получить все книги; можно фильтровать по автору и жанру |
| `GET` | `/books/{book_id}` | Получить книгу по ID |
| `POST` | `/books` | Добавить книгу |
| `PUT` | `/books/{book_id}` | Полностью обновить данные книги |
| `DELETE` | `/books/{book_id}` | Удалить книгу |

Фильтры `author` и `genre` для `GET /books` сравниваются без учёта регистра. Их можно использовать вместе, например: `/books?author=George%20Orwell&genre=Dystopian`.

### Формат книги

```json
{
  "title": "The Hobbit",
  "author": "J.R.R. Tolkien",
  "year": 1937,
  "genre": "Fantasy"
}
```

Для создания и обновления передаются `title`, `author`, `year` и `genre`. Строковые поля не могут быть пустыми. При создании ID назначается автоматически.

### Примеры запросов

Получить список книг:

```http
GET /books
```

Добавить книгу:

```http
POST /books
Content-Type: application/json

{
  "title": "Dune",
  "author": "Frank Herbert",
  "year": 1965,
  "genre": "Science Fiction"
}
```

Если книга с указанным ID не найдена, API возвращает `404 Not Found`.
