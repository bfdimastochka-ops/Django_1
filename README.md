# Personal Game Collection (Django ORM)

Практична робота з Django: система управління персональною колекцією ігор із використанням Many-to-Many зв’язку між моделями `Game` та `Genre`.

## Моделі

- **`Genre`** (`games/models.py`):
  - `name` — унікальна назва жанру.
- **`Game`** (`games/models.py`):
  - `title` — назва гри;
  - `genres` — зв’язок `ManyToManyField` до `Genre`;
  - `release_year` — рік випуску;
  - `rating` — рейтинг гри (від `0.0` до `10.0`).

## Запуск локально

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python main.py
```

## Запуск тестів

```bash
python manage.py test
```
