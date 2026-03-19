# JWT Calculator

Django-приложение калькулятора с JWT-авторизацией и историей операций.

## Возможности
- вход по JWT
- выполнение операций калькулятора
- сохранение истории операций
- обычный пользователь видит только свои операции
- администратор видит операции всех пользователей
- фильтрация, поиск, сортировка
- администратор может обновлять и удалять записи истории

## Установка
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## JWT
- `POST /api/token/`
- `POST /api/token/refresh/`

## API
- `GET /api/operations/`
- `POST /api/operations/calculate/`
- `GET /api/operations/<id>/`
- `PATCH /api/operations/<id>/`
- `DELETE /api/operations/<id>/`

## Пример запроса
```bash
curl -X POST http://127.0.0.1:8000/api/operations/calculate/ \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{"left_operand": 5, "right_operand": 3, "operator": "+"}'
```
