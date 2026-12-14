# Лікарня

Система для работы с базой данных больницы (PostgreSQL `hospital`): REST API на Python и сайт к нему.

## Структура репозитория

```
backend/     REST API на FastAPI: чтение, добавление, изменение и удаление записей
frontend/    сайт: таблицы, формы, связанные записи
```

Подробности — в [backend/README.md](backend/README.md) и [frontend/README.md](frontend/README.md).

## Быстрый старт

Нужны Python 3.12+ и PostgreSQL с базой `hospital`.

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
copy .env.example .env
```

В `backend/.env` указать пароль от базы в `DATABASE_URL`, затем:

```powershell
uvicorn hospital_api.main:app --reload
```

- Сайт: http://127.0.0.1:8000/
- Документация API: http://127.0.0.1:8000/docs
