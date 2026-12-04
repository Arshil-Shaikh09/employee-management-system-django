# Employee Management System

## Project Overview
The Employee Management System is a backend application developed using Python, Django, and Django REST Framework.

It helps manage employee information through REST APIs.

## Technologies Used
- Python
- Django
- Django REST Framework
- SQLite
- Postman
- Git and GitHub

## Features
- Get all employees API
- Get employee by ID API
- Employee data serialization
- REST API testing using Postman

## Installation and Setup

1. Clone the repository.
2. Create a virtual environment.
3. Activate the virtual environment.
4. Install dependencies:

   `pip install -r requirements.txt`

5. Run migrations:

   `python manage.py migrate`

6. Start the development server:

   `python manage.py runserver`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/employees/` | Get all employees |
| GET | `/api/employees/1/` | Get employee by ID |

## Project Status
Currently under development.