# edo v0.1

## Описание проекта

Проект реализует хранение файлов форматов Word, Excel и PDF. Загружать файлы разрешено только зарегистрированным пользователям.

На данный момент в проекте реализованы два приложения.

- `User` — для регистрации и аутентификации.
- `Word` — для хранения файлов Word.

Frontend реализован на стандартных шаблонах Django.

## Требования и установка

- Python 3.14
- `asgiref==3.13.0`
- `Django==6.1.3`
- `djangorestframework==3.18.3`
- `sqlparse==0.6.1`
- `tzdata==2026.6`

Создание окружения в корне проекта `edo_drf`.

```bash
python -m venv .venv
```

Установка зависимостей.

```bash
python -m pip install -r requirements.txt
```

## Локальный запуск

```bash
cd edo
python manage.py migrate
python manage.py runserver
```
