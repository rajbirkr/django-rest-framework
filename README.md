# Django REST Framework Project
 
A Django project built to learn and practice building REST APIs with [Django REST Framework (DRF)](https://www.django-rest-framework.org/). It includes separate apps for managing **students** and **employees**, plus a general **api** app, all served from a single Django project.
 
## Project Structure
 
```
django-rest-framework/
├── api/                # API app (views, serializers, URL routes)
├── django_rest_main/   # Project configuration (settings, root URLs, WSGI/ASGI)
├── employees/          # Employees app (models, API)
├── students/           # Students app (models, API)
├── db.sqlite3          # SQLite development database
└── manage.py           # Django management script
```
 
## Tech Stack
 
- Python 3.9+
- Django
- Django REST Framework
- SQLite (default development database)
 
## Getting Started
 
### 1. Clone the repository
 
```bash
git clone https://github.com/rajbirkr/django-rest-framework.git
cd django-rest-framework
```
 
### 2. Create and activate a virtual environment
 
```bash
python -m venv venv
 
# macOS / Linux
source venv/bin/activate
 
# Windows
venv\Scripts\activate
```
 
### 3. Install dependencies
 
```bash
pip install django djangorestframework
```
 
> Tip: once everything works, run `pip freeze > requirements.txt` to pin your versions, then others can simply use `pip install -r requirements.txt`.
 
### 4. Apply migrations
 
```bash
python manage.py migrate
```
 
### 5. (Optional) Create an admin user
 
```bash
python manage.py createsuperuser
```
 
### 6. Run the development server
 
```bash
python manage.py runserver
```
 
The API will be available at **http://127.0.0.1:8000/**.
 
## API Endpoints
 
The exact routes are defined in `django_rest_main/urls.py` and each app's `urls.py`. Update the table below to match your project:
 
| Resource  | Endpoint            | Methods                      |
|-----------|---------------------|------------------------------|
| Students  | `/api/v1/students/` | GET, POST                    |
| Student   | `/api/v1/students/<id>/` | GET, PUT, PATCH, DELETE |
| Employees | `/api/v1/employees/` | GET, POST                   |
| Employee  | `/api/v1/employees/<id>/` | GET, PUT, PATCH, DELETE |
 
You can also explore the API in your browser through DRF's built-in browsable API.
 
## Example Requests
 
```bash
# List all students
curl http://127.0.0.1:8000/api/v1/students/
 
# Create a student
curl -X POST http://127.0.0.1:8000/api/v1/students/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Jane Doe", "age": 20}'
```
 
## What You'll Find Here
 
This project is a good reference for common DRF concepts, such as:
 
- Serializers and `ModelSerializer`
- Function-based and class-based views
- Generics, mixins, and ViewSets
- Routers and URL configuration
- CRUD operations over a REST API
 
## Running Tests
 
```bash
python manage.py test
```
 
## Contributing
 
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Commit your changes: `git commit -m "Add my feature"`
4. Push to the branch: `git push origin feature/my-feature`
5. Open a pull request
 
## Author
 
**rajbirkr** - [GitHub](https://github.com/rajbirkr)
 
## License
 
No license has been specified yet. Consider adding one (for example, MIT) if you want others to use or contribute to this project.
 