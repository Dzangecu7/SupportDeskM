# SupportDesk API

REST API для системы обработки обращений пользователей.

## Технологии
- Python
- Django
- Django REST Framework
- PostgreSQL
- JWT Authentication
- Swagger

## Возможности
- Регистрация и авторизация пользователей
- JWT access и refresh tokens
- Создание и управление заявками
- Разграничение прав пользователей и менеджеров
- Комментарии к заявкам
- Фильтрация, поиск и сортировка
- Пагинация
- Swagger-документация

## API endpoints

| Endpoint | Назначение |
|---|---|
| `/api/auth/register/` | Регистрация |
| `/api/auth/login/` | Авторизация |
| `/api/auth/me/` | Текущий пользователь |
| `/api/tickets/` | Список и создание заявок |
| `/api/tickets/{id}/` | Просмотр и изменение заявки |
| `/api/categories/` | Категории |
| `/api/docs/` | Swagger |
| `/admin/` | Панель администратора |

## Запуск проекта

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
python manage.py test
