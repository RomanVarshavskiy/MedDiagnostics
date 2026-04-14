# 🏥 MedDiagnostics

**MedDiagnostics** — это веб-приложение для управления медицинскими услугами, записями пациентов и результатами диагностики.  
Проект построен на **Django + Django REST Framework** с поддержкой Docker и JWT-аутентификации.

---

## 🚀 Функциональность

### 👤 Пользователи
- Регистрация с подтверждением email  
- Аутентификация по email (без username)  
- JWT авторизация (API)  
- Редактирование профиля  
- Разграничение прав (группы и permissions)  
- Блокировка / разблокировка пользователей  

### 🏥 Услуги
- CRUD для медицинских услуг  
- Категории услуг (УЗИ, анализы и т.д.)  
- Загрузка изображений  
- API для получения списка услуг  

### 📅 Записи (Appointments)
- Запись пользователя на услугу  
- Уникальные временные слоты  
- Статусы:
  - `pending`
  - `confirmed`
  - `canceled`
  - `completed`

### 📄 Результаты диагностики
- Загрузка файлов результатов  
- Привязка к записи  
- Просмотр пользователем  

### 📊 Dashboard
- Личный кабинет пользователя  
- Управление записями и результатами  

### 📬 Обратная связь
- Форма обратной связи  
- Сохранение сообщений в базе данных  

### 📖 API
- Django REST Framework  
- JWT (SimpleJWT)  
- Swagger / Redoc документация  

---

## 🛠️ Технологии

- **Python 3.13**
- **Django**
- **Django REST Framework**
- **PostgreSQL**
- **Redis**
- **Docker + Docker Compose**
- **Nginx**
- **Gunicorn**
- **Poetry**
- **drf-spectacular**

---

## 📁 Структура проекта

```bash
apps/
 ├── users          # Пользователи
 ├── services       # Услуги
 ├── appointments   # Записи и результаты
 ├── core           # Главная и контакты
 ├── dashboard      # Личный кабинет
 └── about          # О компании

config/
 ├── settings.py
 ├── urls.py

templates/
static/
media/
```

## ⚙️ Установка и запуск
### 🔧 1. Клонирование
git clone https://github.com/your-username/meddiagnostics.git
cd meddiagnostics
### 📄 2. Настройка .env
cp .env_template .env

- Пример:

SECRET_KEY=your_secret_key
DEBUG=True

POSTGRES_DB=med_db
POSTGRES_USER=med_user
POSTGRES_PASSWORD=med_pass
POSTGRES_HOST=db
POSTGRES_PORT=5432

EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your_email@gmail.com
EMAIL_HOST_PASSWORD=your_password

LOCATION=redis://redis:6379/1
## 🐳 3. Запуск Docker
docker-compose up --build

### После запуска:

Приложение: http://localhost
Админка: http://localhost/admin
Swagger: http://localhost/api/docs/swagger/
Redoc: http://localhost/api/docs/redoc/
## 🧱 4. Миграции
docker-compose exec web python manage.py migrate
## 👑 5. Суперпользователь
docker-compose exec web python manage.py createsuperuser
## 🔐 API Аутентификация
- Получение токена
POST /api/token/
{
  "email": "user@example.com",
  "password": "password"
}
- Обновление токена
POST /api/token/refresh/
### 📚 API Документация
Swagger: /api/docs/swagger/
Redoc: /api/docs/redoc/
### 📦 Кэширование
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.redis.RedisCache",
        "LOCATION": os.getenv("LOCATION"),
    }
}
### 🧾 Логирование
general.log — общие события
errors.log — ошибки
### 📂 Статика и медиа
Static: /static/
Media: /media/

В продакшене используется Nginx для раздачи файлов.

## 🧪 Тестирование
pytest

### Покрытие:

coverage run -m pytest
coverage report
## 📌 Особенности
- Кастомная модель пользователя (email вместо username)
- Email-подтверждение регистрации
- Уникальные слоты записи (DB constraint)
- Разделение бизнес-логики (services.py)
- JWT авторизация
## 🚀 Возможные улучшения
- Celery + Redis
- Онлайн-оплата
- WebSocket уведомления
- CI/CD
- Production deployment
### 👨‍💻 Автор

Проект выполнен в учебных и портфолио целях.