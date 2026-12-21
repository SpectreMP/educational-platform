# Образовательная платформа для обучения программированию

Веб-платформа для интерактивного изучения основ алгоритмизации и программирования с визуальным нодовым конструктором кода, 3D-визуализацией выполнения задач и системой управления курсами.

## Стек технологий

**Frontend:**

![React 19](https://img.shields.io/badge/React-19-61DAFB?style=flat-square&logo=react&logoColor=black) ![TypeScript](https://img.shields.io/badge/TypeScript-5.7-3178C6?style=flat-square&logo=typescript&logoColor=white) ![React Router 7](https://img.shields.io/badge/React_Router-7-CA4245?style=flat-square&logo=reactrouter&logoColor=white) ![Vite](https://img.shields.io/badge/Vite-6-646CFF?style=flat-square&logo=vite&logoColor=white) ![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-4-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white) ![ReactFlow](https://img.shields.io/badge/ReactFlow-11-FF0072?style=flat-square) ![Babylon.js](https://img.shields.io/badge/Babylon.js-8-BB464B?style=flat-square&logo=babylondotjs&logoColor=white)

**Backend:**

![Python](https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?style=flat-square&logo=fastapi&logoColor=white) ![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-D71F00?style=flat-square) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![PyJWT](https://img.shields.io/badge/JWT-PyJWT-000000?style=flat-square&logo=jsonwebtokens&logoColor=white)

## Скриншоты

<table>
  <tr>
    <td width="33%" align="center" valign="top">
      <a href="docs/screenshots/home.png">
        <img src="docs/screenshots/thumbs/home.png" alt="Главная страница" width="100%" />
      </a>
      <br />
      <sub>Главная страница</sub>
    </td>
    <td width="33%" align="center" valign="top">
      <a href="docs/screenshots/course-detail.png">
        <img src="docs/screenshots/thumbs/course-detail.png" alt="Страница курса" width="100%" />
      </a>
      <br />
      <sub>Страница курса и учебный план</sub>
    </td>
    <td width="33%" align="center" valign="top">
      <a href="docs/screenshots/my-courses.png">
        <img src="docs/screenshots/thumbs/my-courses.png" alt="Мои курсы" width="100%" />
      </a>
      <br />
      <sub>Мои курсы и прогресс обучения</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" align="center" valign="top">
      <a href="docs/screenshots/level-walkthrough.png">
        <img src="docs/screenshots/thumbs/level-walkthrough.png" alt="Прохождение 3D-уровня и симуляция" width="100%" />
      </a>
      <br />
      <sub>Прохождение 3D-уровня и симуляция</sub>
    </td>
    <td width="33%" align="center" valign="top">
      <a href="docs/screenshots/data-flow.png">
        <img src="docs/screenshots/thumbs/data-flow.png" alt="Потоки данных и пошаговое выполнение" width="100%" />
      </a>
      <br />
      <sub>Потоки данных и пошаговое выполнение</sub>
    </td>
    <td width="33%" align="center" valign="top">
      <a href="docs/screenshots/node-types.png">
        <img src="docs/screenshots/thumbs/node-types.png" alt="Типы нодов" width="100%" />
      </a>
      <br />
      <sub>Типы нодов (логика и 3D-действия)</sub>
    </td>
  </tr>
</table>

## Основные возможности

- **Визуальный нодовый редактор** на базе ReactFlow: переменные, присваивание, арифметические и логические операции, условия, циклы, пошаговое и полное выполнение с консолью вывода.
- **3D-визуализация и прохождение уровней** на Babylon.js: выполнение нодовых алгоритмов в интерактивной 3D-сцене, просмотр моделей и редактор уровней.
- **Управление проектами**: сохранение на клиенте, версионирование, экспорт и импорт в формате JSON.
- **Каталог и конструктор курсов**: фильтрация, поиск, запись на курсы, создание и редактирование курсов и уроков.
- **Аутентификация и роли**: регистрация и вход с JWT (access/refresh токены), альтернативный вход через VK OAuth, ролевая модель (`user`, `teacher`, `admin`).
- **Файловый менеджер**: работа с папками, загрузка и скачивание файлов, генерация превью изображений.

## Структура проекта

```text
educational-platform/
├── frontend/               # Клиентское приложение (React 19, React Router 7, Vite, Tailwind CSS)
│   └── app/
│       ├── api/            # Клиенты REST API (axios)
│       ├── node-editor/    # Визуальный нодовый редактор (ReactFlow)
│       ├── nodes/          # Модели и фабрика нодов
│       ├── tile-editor/    # Редактор 3D-уровней (Babylon.js)
│       ├── level-walkthrough/ # Прохождение 3D-заданий
│       ├── courses/        # Каталог и фильтрация курсов
│       ├── create-course/  # Создание и редактирование курсов и уроков
│       ├── fileManager/    # Файловый менеджер
│       └── routes/         # Маршруты React Router
├── backend/                # Серверное приложение (FastAPI, SQLAlchemy, PostgreSQL)
│   ├── main.py             # Точка входа FastAPI (root_path="/api")
│   ├── requirements.txt    # Зависимости Python
│   └── app/
│       ├── api/            # Роутеры (auth, users, courses, files)
│       ├── core/           # Конфигурация, подключение к БД, ORM-модели, Pydantic-схемы
│       └── utils/          # JWT/авторизация, VK OAuth, логика курсов и файлов
└── docs/
    └── screenshots/        # Скриншоты интерфейса для README
```

## Локальный запуск (режим разработки)

### 1. Backend

Требуется Python 3 и запущенный сервер PostgreSQL.

1. Перейдите в директорию `backend`:
   ```bash
   cd backend
   ```
2. Создайте и активируйте виртуальное окружение:
   ```bash
   python -m venv venv
   source venv/bin/activate      # Linux / macOS
   venv\Scripts\activate         # Windows
   ```
3. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```
4. Создайте файл `.env` на основе `.env.example` и укажите параметры:
   - `DATABASE_URL` — строка подключения к PostgreSQL (например, `postgresql://user:password@localhost:5432/dbname`);
   - `SECRET_KEY`, `ALGORITHM` — ключ и алгоритм для JWT;
   - `BASE_FOLDER_DIR`, `THUMBNAIL_DIR` — локальные директории для файлов и превью;
   - `CORS_ORIGINS` — адреса фронтенда (для локального запуска Vite обычно `http://localhost:5173,http://127.0.0.1:5173`);
   - `VK_CLIENT_ID`, `VK_CLIENT_SECRET`, `VK_REDIRECT_URI` — при использовании входа через VK OAuth.
5. Запустите сервер разработки (таблицы БД и директории для статики создаются автоматически при старте):
   ```bash
   fastapi dev main.py
   ```
   Сервер будет доступен на `http://127.0.0.1:8000`, интерактивная документация Swagger (при `ENVIRONMENT=development`) — по адресу `http://127.0.0.1:8000/api/docs` (или `/docs` при локальном `fastapi dev` без прокси).

### 2. Frontend

Требуется Node.js (рекомендуется v20+).

1. Перейдите в директорию `frontend`:
   ```bash
   cd frontend
   ```
2. Установите зависимости:
   ```bash
   npm install
   ```
3. Создайте файл `.env` на основе `.env.example` и укажите адрес API:
   ```env
   VITE_API_URL=http://127.0.0.1:8000
   ```
4. Запустите dev-сервер:
   ```bash
   npm run dev
   ```
   По умолчанию приложение откроется на `http://localhost:5173`. Маршруты нодового редактора (`/node-editor`) и 3D-редактора (`/tile-editor`) можно открыть и без подключённого бэкенда.

## Авторы

- Мартиросов С.Е. (АСУб-21-1)
- Побойня М.С. (АСУб-21-1)
- Черкашин Н.О. (ЭВМб-21-1)
