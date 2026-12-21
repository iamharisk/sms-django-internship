# Student Management System (SMS)

A web-based Student Management System built with **Python and Django** as part of a three-week Django internship project.

The application provides a centralized interface for managing students, departments, courses, and enrollments. It includes CRUD operations, search and filtering, pagination, form validation, a responsive dashboard, and a customized Django administration interface.

## Features

### Student Management
- Create, view, update, and delete student records.
- Upload and display student profile images.
- Search students by name, email, and roll number.
- Filter students by department and active status.
- Sort student records.
- Paginate student lists.
- Handle invalid student IDs with appropriate 404 responses.

### Department Management
- Create, view, update, and delete departments.
- Manage department-related student and course records.
- Protect departments from deletion when related students exist.

### Course Management
- Create, view, update, and delete courses.
- Associate courses with departments.
- Search courses by title and code.
- Filter courses by department.
- Sort and paginate course records.
- Validate credit hours and duplicate course codes.

### Enrollment Management
- Create, view, update, and delete enrollments.
- Associate students with courses.
- Prevent duplicate student-course enrollments.
- Display enrollment statuses.
- Handle related-record deletion according to model relationships.

### Dashboard and User Interface
- Dashboard with five summary cards.
- Recent student registrations and enrollments.
- Responsive navigation bar and sidebar.
- Mobile-friendly layout.
- Django messages for successful operations and errors.
- Reusable templates using Django template inheritance.
- Tailwind CSS styling.

### Django Administration
- Customized Django Jazzmin admin interface.
- Registered and configured all four models.
- Search, filtering, and organized model administration.

### Technical Features
- Django ModelForms and form validation.
- Function-Based Views (FBVs) and Class-Based Views (CBVs).
- Student CRUD implemented using generic CBVs.
- Search, filtering, sorting, and pagination.
- Django ORM relationships and constraints.
- Static and media file handling.
- WhiteNoise configuration for static files.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Django 5.2 | Backend web framework |
| SQLite3 | Database |
| HTML5 | Page structure |
| Tailwind CSS | Responsive UI styling |
| Django Jazzmin | Admin customization |
| Pillow | Image processing |
| WhiteNoise | Static file serving |
| Git and GitHub | Version control |

## Project Structure

```text
sms_project/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── departments/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── students/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   └── admin.py
│
├── courses/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── enrollment_urls.py
│   └── admin.py
│
├── templates/
│   ├── base.html
│   └── ...
│
├── static/
├── media/
├── staticfiles/
├── docs/
│   ├── screenshots/
│   └── TESTING.md
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

*Note: This structure highlights the main project files. Individual apps may contain additional templates, forms, migrations, and supporting files.*

## Database Models and Relationships

The project uses four main Django models:

- **Department:** Stores department information.
- **Student:** Stores student information and belongs to a department.
- **Course:** Stores course information and belongs to a department.
- **Enrollment:** Connects students and courses and stores enrollment information.

### Relationship Overview

- One department can have multiple students.
- One department can have multiple courses.
- One student can enroll in multiple courses.
- One course can have multiple students.
- Enrollment connects Student and Course using ForeignKey relationships.

The Enrollment model also uses a uniqueness constraint to prevent duplicate enrollment records for the same student and course.

## Sample Database Data

The initial sample database contains:

| Model | Records |
|---|---:|
| Departments | 4 |
| Students | 20 |
| Courses | 8 |
| Enrollments | 25 |

Additional data distribution and relationship checks were performed during development.

### Constraint Testing

- Duplicate student-course enrollment was rejected.
- Department deletion was protected when related students existed.
- Enrollment and course relationships were tested.

## Installation and Setup

Follow these instructions to run the project locally.

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd sms_project
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the actual repository URL.

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply database migrations

```bash
python manage.py migrate
```

### 5. Create an administrator account

```bash
python manage.py createsuperuser
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open the application:

```text
http://127.0.0.1:8000/
```

Open Django Admin:

```text
http://127.0.0.1:8000/admin/
```

## Testing

The project includes manual testing and Django system checks.

Run the following commands:

```bash
python manage.py check
```

Check for missing migrations:

```bash
python manage.py makemigrations --check --dry-run
```

Run Django tests:

```bash
python manage.py test
```

Detailed manual testing results are documented in:

```text
docs/TESTING.md
```

## Function-Based Views vs Class-Based Views

During Week 3, the student management views were converted from Function-Based Views to Django generic Class-Based Views.

The following views were implemented:

- `StudentListView`
- `StudentDetailView`
- `StudentCreateView`
- `StudentUpdateView`
- `StudentDeleteView`

### Key Differences

| Function-Based Views | Class-Based Views |
|---|---|
| Defined using functions | Defined using classes |
| Use explicit request handling | Use methods such as `get()` and `post()` |
| More manual implementation | Reuse Django's generic view functionality |
| Suitable for custom workflows | Useful for common CRUD operations |

Using CBVs helped reduce repetitive code and made the student CRUD implementation more organized.

# Screenshots

## Dashboard Screenshots


Screenshots of the application are available in `docs/screenshots/`.

### Dashboard Desktop
![Dashboard](docs/screenshots/dashboard-desktop.png)

### Dashboard Desktop
![Dashboard](docs/screenshots/dashboard-mobile.png)


### Admin Interface

![Jazzmin Login](docs/screenshots/login.png)

### Dashboard

![Dashboard](docs/screenshots/dashboard.png)

### Departments

![Departments](docs/screenshots/departments.png)

### Students

![Students](docs/screenshots/Students01.png)

![Students](docs/screenshots/Students02.png)

### Courses

![Courses](docs/screenshots/Courses.png)

### Enrollments

![Enrollments](docs/screenshots/Enrollments01.png)

![Enrollments](docs/screenshots/Enrollments02.png)

*Additional screenshots of pagination, forms, delete confirmation, and responsive mobile layouts can be added as they are captured.*

## Learning Outcomes

Through this project, I gained practical experience with:

- Building Django applications using multiple apps.
- Designing database models and relationships.
- Working with Django ORM and query optimization.
- Creating and validating Django forms.
- Implementing complete CRUD functionality.
- Implementing search, filtering, sorting, and pagination.
- Understanding Function-Based Views and Class-Based Views.
- Configuring static files, media files, and WhiteNoise.
- Building responsive interfaces with Tailwind CSS.
- Managing projects using Git and GitHub.

## Project Information

**Project:** Student Management System  
**Program:** Django Internship Program  
**Duration:** Three weeks  
**Backend:** Python and Django  
**Database:** SQLite3  

---

Developed as a practical project to strengthen Django backend development skills.
