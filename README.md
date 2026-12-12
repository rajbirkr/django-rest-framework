# Django REST Framework Project
 
A small Django project for learning and practising REST APIs with [Django REST Framework (DRF)](https://www.django-rest-framework.org/). It exposes CRUD endpoints for **students** and **employees**, written in two styles: function-based views (students) and class-based `APIView`s (employees).
 
## Project Structure
 
```
django-rest-framework/
├── api/                    # REST API: views, serializers, URL routes
│   ├── serializers.py      # StudentSerializer, EmployeeSerializer
│   ├── urls.py             # API routes
│   └── views.py            # Function-based and class-based API views
├── apps/                   # Django apps that hold the data models
│   ├── employees/          # Employee model
│   └── students/           # Student model (+ a simple "Hello Students" page)
├── django_rest_main/       # Project config (settings, root URLs, WSGI/ASGI)
├── db.sqlite3              # SQLite development database
└── manage.py
```
 
`students` and `employees` live inside the `apps/` package and own the models. The `api` app imports those models and serves them as JSON.
 
## Tech Stack
 
- Python 3
- Django
- Django REST Framework
- SQLite
 
## Getting Started
 
```bash
# 1. Clone
git clone https://github.com/rajbirkr/django-rest-framework.git
cd django-rest-framework
 
# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
 
# 3. Install dependencies
pip install django djangorestframework
 
# 4. Apply migrations
python manage.py migrate
 
# 5. (Optional) Create an admin user
python manage.py createsuperuser
 
# 6. Run the server
python manage.py runserver
```
 
The project is now running at **http://127.0.0.1:8000/**.
 
## Endpoints
 
| URL | Methods | Description |
| --- | --- | --- |
| `/admin/` | - | Django admin |
| `/students/` | GET | Plain Django view that returns "Hello Students" |
| `/api/v1/students/` | GET, POST | List all students / create a student |
| `/api/v1/students/<id>/` | GET, PUT, DELETE | Retrieve / update / delete a student |
| `/api/v1/employees/` | GET, POST | List all employees / create an employee |
| `/api/v1/employees/<id>/` | GET, PUT, DELETE | Retrieve / update / delete an employee |
 
## Data Models
 
**Student** (`apps/students/models.py`)
 
| Field | Type |
| --- | --- |
| `student_id` | CharField (max 10) |
| `name` | CharField (max 100) |
| `branch` | CharField (max 100) |
 
**Employee** (`apps/employees/models.py`)
 
| Field | Type |
| --- | --- |
| `emp_id` | CharField (max 20) |
| `emp_name` | CharField (max 50) |
| `designation` | CharField (max 15) |
 
## Example Requests
 
```bash
# List students
curl http://127.0.0.1:8000/api/v1/students/
 
# Create a student
curl -X POST http://127.0.0.1:8000/api/v1/students/ \
  -H "Content-Type: application/json" \
  -d '{"student_id": "S001", "name": "Jane Doe", "branch": "Computer Science"}'
 
# Create an employee
curl -X POST http://127.0.0.1:8000/api/v1/employees/ \
  -H "Content-Type: application/json" \
  -d '{"emp_id": "E001", "emp_name": "John Smith", "designation": "Developer"}'
 
# Update an employee
curl -X PUT http://127.0.0.1:8000/api/v1/employees/1/ \
  -H "Content-Type: application/json" \
  -d '{"emp_id": "E001", "emp_name": "John Smith", "designation": "Manager"}'
 
# Delete an employee
curl -X DELETE http://127.0.0.1:8000/api/v1/employees/1/
```
 
You can also try every endpoint in the browser through DRF's browsable API.
 
## DRF Concepts Covered
 
- `ModelSerializer`
- Function-based views with `@api_view`
- Class-based views with `APIView`
- Mixins and `GenericAPIView` (included as a commented-out alternative in `api/views.py`)
- Manual URL routing with `path()` and `include()`
 
## Running Tests
 
```bash
python manage.py test
```
 
## Author
 
**rajbirkr** - [GitHub](https://github.com/rajbirkr)
 