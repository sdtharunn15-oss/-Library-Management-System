Library Management System

A RESTful Library Management System built using **FastAPI**, **SQLAlchemy**, **SQLite**, and **JWT Authentication**. The system allows administrators to manage books and members to borrow and return books with proper validation and business rules.


Features

Authentication

* User Registration
* User Login
* JWT Authentication
* Role-Based Authorization (Admin / Member)

Book Management

* Add a Book
* View All Books
* View Book by ID
* Update Book Details
* Soft Delete Book
* Search Books by Title or Author
* Filter Books by Category
* Pagination Support

Member Management

* Add Member
* View All Members
* View Member by ID
* View Books Issued to a Member

Book Issue & Return

* Issue Book to Member
* Return Book
* Prevent Duplicate Active Issues
* Prevent Issuing Unavailable Books
* Automatically Update Available Copies


Tech Stack

* Python 3.12
* FastAPI
* SQLAlchemy
* SQLite
* Pydantic
* JWT (python-jose)
* Passlib (bcrypt)
* Uvicorn



Project Structure

text
library_management_system2/
│
├── auth/
│   ├── dependencies.py
│   ├── jwt.py
│   └── __init__.py
│
├── models/
│   ├── book.py
│   ├── issue.py
│   ├── member.py
│   ├── user.py
│   └── __init__.py
│
├── routes/
│   ├── auth.py
│   ├── books.py
│   ├── issues.py
│   └── members.py
│
├── schemas/
│   ├── book.py
│   ├── issue.py
│   ├── member.py
│   ├── user.py
│   └── __init__.py
│
├── services/
│   ├── auth_service.py
│   ├── book_service.py
│   ├── issue_service.py
│   └── __init__.py
│
├── database.py
├── main.py
├── library.db
├── requirements.txt
├── README.md
└── .env




Installation

Clone the repository

bash
git clone <repository-url>
cd library_management_system2


Create a virtual environment

bash
python -m venv venv


Activate the virtual environment

Windows

bash
venv\Scripts\activate


Install dependencies

bash
pip install -r requirements.txt




Environment Variables

Create a `.env` file in the project root.

env
SECRET_KEY=your_secret_key
ALGORITHM=HS256




Run the Application

bash
uvicorn main:app --reload


Server:


http://127.0.0.1:8000


Swagger UI:


http://127.0.0.1:8000/docs


ReDoc:


http://127.0.0.1:8000/redoc




API Endpoints

Authentication

| Method | Endpoint         | Description   |
| ------ | ---------------- | ------------- |
| POST   | `/auth/register` | Register User |
| POST   | `/auth/login`    | Login User    |

Books

| Method | Endpoint           | Description      |
| ------ | ------------------ | ---------------- |
| POST   | `/books/`          | Add Book         |
| GET    | `/books/`          | Get All Books    |
| GET    | `/books/{book_id}` | Get Book by ID   |
| PUT    | `/books/{book_id}` | Update Book      |
| DELETE | `/books/{book_id}` | Soft Delete Book |

### Members

| Method | Endpoint                     | Description                |
| ------ | ---------------------------- | -------------------------- |
| POST   | `/members/`                  | Add Member                 |
| GET    | `/members/`                  | Get All Members            |
| GET    | `/members/{member_id}`       | Get Member by ID           |
| GET    | `/members/{member_id}/books` | Get Books Issued to Member |

Issues

| Method | Endpoint                     | Description |
| ------ | ---------------------------- | ----------- |
| POST   | `/issues/`                   | Issue Book  |
| PUT    | `/issues/returns/{issue_id}` | Return Book |

Business Rules

* Only authenticated users can access protected endpoints.
* JWT-based authentication is used.
* Role-based authorization for Admin and Member users.
* Duplicate ISBNs are not allowed.
* Duplicate active book issues are prevented.
* Books cannot be issued when no copies are available.
* Returning a book automatically increases available copies.
* Books are soft deleted instead of permanently removed.
* Member phone numbers are validated.



Validation

* Email validation
* Phone number validation
* Required field validation
* ISBN uniqueness
* Available copies validation
* Duplicate issue prevention


Testing

The APIs can be tested using:

* Swagger UI (`/docs`)
* ReDoc (`/redoc`)


Future Enhancements

* PostgreSQL/MySQL support
* Docker deployment
* Alembic database migrations
* Unit and integration tests
* Fine calculation for overdue books
* Book reservation feature



Author

Tharun
