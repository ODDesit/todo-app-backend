# Todo App Backend

Backend REST API для приложения Todo, разработанный с использованием **FastAPI**, **SQLAlchemy 2.0**, **Pydantic 2** и **PostgreSQL**.

Проект предоставляет CRUD-операции для задач и категорий и предназначен для работы с [Todo App Frontend](https://github.com/makedonsky-it/todo-app-frontend).

> **Область проекта:** frontend — это готовый сторонний проект, созданный [makedonsky-it](https://github.com/makedonsky-it). В данном репозитории находится реализация backend. На текущий момент задачи и категории обрабатываются как отдельные сущности и не связаны между собой.

## Возможности

- REST API для работы с задачами и категориями
- Создание, получение, обновление и удаление записей
- Интеграция с базой данных PostgreSQL
- ORM-модели на SQLAlchemy 2.0
- Валидация входящих данных и сериализация ответов с помощью Pydantic
- Слоистая архитектура: Router → Service → Repository → Database
- Dependency Injection для сессий базы данных и сервисов
- Интерактивная документация API на Swagger UI
- Настройка CORS для локальной разработки frontend (`http://localhost:3000`)

## Используемые технологии

- **Python** — основной язык разработки
- **FastAPI** — фреймворк для создания API
- **Uvicorn** — ASGI-сервер для запуска приложения
- **SQLAlchemy 2.0** — ORM и взаимодействие с базой данных
- **PostgreSQL** — реляционная база данных
- **Psycopg 3** — драйвер для PostgreSQL
- **Pydantic 2** — валидация данных и сериализация
- **python-dotenv** — загрузка переменных окружения из `.env`

## Структура проекта

```text
.
├── src/
│   ├── main.py                  # Создание FastAPI-приложения и запуск
│   ├── api/
│   │   ├── dependencies.py      # Внедрение зависимостей
│   │   └── routers/
│   │       ├── task.py          # Эндпоинты для задач
│   │       └── category.py      # Эндпоинты для категорий
│   ├── core/
│   │   └── config.py            # Конфигурация приложения
│   ├── db/
│   │   └── session.py           # Движок SQLAlchemy и фабрика сессий
│   ├── models/
│   │   ├── base.py              # Declarative Base и UUID первичный ключ
│   │   ├── task.py              # ORM-модель задачи
│   │   └── category.py          # ORM-модель категории
│   ├── repositories/
│   │   ├── task.py              # Операции с задачами в БД
│   │   └── category.py          # Операции с категориями в БД
│   ├── schemas/
│   │   ├── task.py              # Схемы запросов и ответов для задач
│   │   └── category.py          # Схемы запросов и ответов для категорий
│   └── services/
│       ├── task.py              # Бизнес-логика задач
│       └── category.py          # Бизнес-логика категорий
├── .gitignore
├── README.md
└── requirements.txt
```

## Архитектура

Приложение использует слоистую архитектуру:

```text
HTTP Request
     ↓
  API Router
     ↓
   Service
     ↓
 Repository
     ↓
 PostgreSQL
```

- **Router** принимает HTTP-запросы, проверяет входящие данные через Pydantic-схемы и формирует HTTP-ответы.
- **Service** содержит логику приложения и обрабатывает ситуации, например, когда запрашиваемая запись не найдена.
- **Repository** отвечает за запросы к базе данных и операции сохранения данных.
- **Model** описывает структуру таблиц базы данных с помощью SQLAlchemy ORM.
- **Schema** определяет формат входящих данных и ответов API.

Такое разделение позволяет отделить обработку HTTP-запросов, бизнес-логику и работу с базой данных друг от друга, упрощая поддержку проекта.

## API

Все эндпоинты доступны по следующим адресам.

### Задачи (Tasks)

| Метод | Эндпоинт | Описание | Успешный ответ |
| --- | --- | --- | --- |
| `GET` | `/tasks` | Получить список всех задач | `200 OK` |
| `POST` | `/tasks` | Создать задачу | `201 Created` |
| `PATCH` | `/tasks/{task_id}` | Обновить задачу | `200 OK` |
| `DELETE` | `/tasks/{task_id}` | Удалить задачу | `204 No Content` |

Пример запроса для создания задачи:

```http
POST /tasks
Content-Type: application/json
```

```json
{
  "title": "Завершить проект"
}
```

Пример запроса для обновления задачи:

```http
PATCH /tasks/{task_id}
Content-Type: application/json
```

```json
{
  "completed": true
}
```

Пример ответа с данными задачи:

```json
{
  "id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "title": "Завершить проект",
  "completed": false
}
```

### Категории (Categories)

| Метод | Эндпоинт | Описание | Успешный ответ |
| --- | --- | --- | --- |
| `GET` | `/categories` | Получить список всех категорий | `200 OK` |
| `POST` | `/categories` | Создать категорию | `201 Created` |
| `PATCH` | `/categories/{category_id}` | Обновить категорию | `200 OK` |
| `DELETE` | `/categories/{category_id}` | Удалить категорию | `204 No Content` |

Пример запроса для создания категории:

```http
POST /categories
Content-Type: application/json
```

```json
{
  "name": "Работа"
}
```

Пример ответа с данными категории:

```json
{
  "id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "name": "Работа"
}
```

При обновлении или удалении несуществующей задачи или категории API возвращает `404 Not Found`.

## Установка и запуск

### Требования

- Python 3.10 или новее
- PostgreSQL
- Git

### 1. Клонирование репозитория

```bash
git clone https://github.com/YOUR_USERNAME/todo-app-backend.git
cd todo-app-backend
```

Замените `YOUR_USERNAME` на свой логин GitHub после создания репозитория.

### 2. Создание и активация виртуального окружения

**Windows (PowerShell):**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Windows (Командная строка / CMD):**

```bat
py -m venv .venv
.venv\Scripts\activate.bat
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Установка зависимостей

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Настройка базы данных

Создайте базу данных PostgreSQL для приложения. Скопируйте файл `.env.example` в файл `.env` в корневой папке проекта (рядом с `requirements.txt`).

**Windows (PowerShell):**

```powershell
Copy-Item .env.example .env
```

**macOS / Linux:**

```bash
cp .env.example .env
```

Откройте `.env` и замените шаблонные значения на свои данные PostgreSQL и название базы данных. Строка подключения имеет следующий формат:

```env
DATABASE_URL=postgresql+psycopg://USER:PASSWORD@localhost:5432/DATABASE_NAME
```

**Не добавляйте файл `.env` в Git.** В нём находятся локальные настройки и, возможно, учётные данные. Файл `.gitignore` уже исключает `.env` из системы контроля версий.

При запуске приложения текущая реализация автоматически создаёт таблицы, описанные в SQLAlchemy-моделях, если они ещё не существуют.

### 5. Запуск приложения

```bash
uvicorn src.main:app --reload --port 8080
```

После запуска API будет доступен по адресам:

- **Базовый адрес API:** <http://127.0.0.1:8080>
- **Swagger UI:** <http://127.0.0.1:8080/docs>
- **ReDoc:** <http://127.0.0.1:8080/redoc>

Для локальной разработки frontend в настройках CORS разрешён источник `http://localhost:3000`.

## Подключение frontend

Backend можно использовать совместно со следующим frontend-проектом:

**[Todo App Frontend — makedonsky-it](https://github.com/makedonsky-it/todo-app-frontend)**

Frontend является отдельным ранее созданным проектом. Он используется в качестве пользовательского интерфейса для демонстрации и интеграции с данным API, не входит в этот репозиторий и не представлен как моя собственная разработка.

Чтобы запустить приложение целиком, запустите backend и настройте/запустите frontend согласно инструкции в его репозитории. Убедитесь, что базовый URL API во frontend указывает на адрес и порт запущенного backend.

## Текущие ограничения

- Задачи и категории являются отдельными сущностями и пока не связаны между собой.
- При запуске приложение использует `SQLAlchemy create_all()` для создания таблиц вместо инструмента миграций базы данных.
- Аутентификация и авторизация пользователей не реализованы.
- Автоматизированные тесты в репозитории отсутствуют.

## Лицензия и указание авторства

Backend-код в данном репозитории поддерживается его автором. Frontend поддерживается отдельно проектом [makedonsky-it](https://github.com/makedonsky-it/todo-app-frontend) и регулируется лицензией и условиями исходного репозитория. Информацию о лицензии frontend следует смотреть в оригинальном репозитории.
