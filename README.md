# 🔐 Authentication API (FastAPI)

A production-style **Authentication API** built using **Python & FastAPI**, implementing secure **JWT-based authentication** with PostgreSQL.

This project is part of a larger **Backend Projects Portfolio** focused on real-world backend engineering practices.

---

## 🚀 Features

* User Registration
* User Login
* Password hashing using **bcrypt**
* JWT Access Token generation
* PostgreSQL database integration
* SQLAlchemy ORM
* Clean project structure
* Swagger/OpenAPI documentation

---

## 🛠 Tech Stack

* **Language**: Python 3.11+
* **Framework**: FastAPI
* **Database**: PostgreSQL
* **ORM**: SQLAlchemy
* **Authentication**: JWT (python-jose)
* **Password Hashing**: passlib + bcrypt
* **Server**: Uvicorn

---

## 📂 Project Structure

```
auth-api-fastapi/
 ├── app/
 │   ├── main.py
 │   ├── config.py
 │   ├── database.py
 │   ├── create_db.py
 │   ├── models/
 │   │   └── user.py
 │   ├── schemas/
 │   │   └── user.py
 │   ├── routers/
 │   │   └── auth.py
 │   └── utils/
 │       ├── security.py
 │       └── jwt.py
 ├── requirements.txt
 ├── .env.example
 └── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone https://github.com/manoj7034/auth-api-fastapi.git
cd auth-api-fastapi
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure Environment Variables

Create `.env` from `.env.example`:

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/postgres
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

## 🗄 Database Setup

Ensure PostgreSQL is running and the schema exists.

Run table creation script:

```bash
python -m app.create_db
```

---

## ▶️ Run the Application

```bash
uvicorn app.main:app --reload
```

Open Swagger UI:
👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🔐 API Endpoints

### Register

`POST /auth/register`

```json
{
  "email": "user@example.com",
  "password": "strongpassword"
}
```

### Login

`POST /auth/login`

```json
{
  "email": "user@example.com",
  "password": "strongpassword"
}
```

---

## 📌 Future Enhancements

* Protected route `/auth/me`
* JWT validation dependency
* Refresh tokens
* Role-based access
* Unit tests
* Docker support

---

## 📖 License

This project is for learning and portfolio purposes.

---

## 👤 Author

**Manoj Kumar Nallavelli**
Python Backend Developer
