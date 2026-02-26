# Task Manager API (Django + DRF)

A secure RESTful Task Manager API built using Django REST Framework with JWT authentication.
The API allows users to register, log in, and perform CRUD operations on tasks.

---

## 🚀 Features

* User Registration & Login
* JWT Authentication
* Create, Read, Update, Delete Tasks
* User-specific task access
* Pagination support
* Swagger API documentation
* Unit tests included

---

## 🧱 Tech Stack

* Python
* Django
* Django REST Framework
* SimpleJWT
* drf-yasg (Swagger)
* SQLite

---

## ⚙️ Setup

```bash
git clone https://github.com/ayush-baghel-dev/task-manager-api-django.git
cd task-manager-api-django
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

---

## 🔐 Authentication

### Register

**POST** `/api/register/`

```json
{
  "username": "ayush",
  "password": "1234"
}
```

### Login

**POST** `/api/login/`

Use the access token in headers:

```
Authorization: Bearer <access_token>
```

---

## 📚 Main Endpoints

* `GET /api/tasks/` — List tasks
* `POST /api/tasks/` — Create task
* `GET /api/tasks/{id}/` — Task detail
* `PUT /api/tasks/{id}/` — Update task
* `DELETE /api/tasks/{id}/` — Delete task

---

## 📘 API Docs

Swagger UI available at:

```
http://127.0.0.1:8000/swagger/
```

---

## 🧪 Run Tests

```bash
python manage.py test
```

---

## 👨‍💻 Author

**Ayush Baghel**
