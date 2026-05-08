# Students API

Simple REST API built with FastAPI and SQLite for student management.

## Features

* Create students
* List all students
* Search student by ID
* Update student data
* Delete students
* Validation to prevent duplicate students

## Technologies

* Python
* FastAPI
* SQLite
* Pydantic

## Project Structure

```plaintext
app/
│
├── main.py
├── database.py
├── schemas.py
│
└── routes/
    └── students.py
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Create virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install fastapi uvicorn
```

## Run the Project

```bash
uvicorn app.main:app --reload
```

## API Endpoints

### Get all students

```http
GET /student
```

### Get student by ID

```http
GET /student/{id}
```

### Create student

```http
POST /student
```

Example body:

```json
{
  "name": "John",
  "course": "Computer Science",
  "age": 20
}
```

### Update student

```http
PUT /student/{id}
```

### Delete student

```http
DELETE /student/{id}
```

## Future Improvements

* SQLAlchemy ORM
* PostgreSQL support
* Authentication with JWT
* Response Models
* Better project architecture
