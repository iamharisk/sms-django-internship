
# Student Management System

## Project Description

This is a Student Management System built using
Python and Django.

The system will manage students, departments,
courses, and student enrollments.

## Technologies Used

- Python
- Django 5.2
- SQLite3

## Project Structure

- manage.py: Used to run Django commands.
- config/settings.py: Contains project settings.
- config/urls.py: Manages project URLs.
- config/asgi.py: ASGI application entry point.
- config/wsgi.py: WSGI application entry point.

## Current Progress

- Django project initialized.
- Virtual environment created.
- Database migrations completed.
- Development server running successfully.



## Task 6: Data Entry and Constraint Testing

### Sample Data
- Departments: 4
- Students: 20
- Courses: 8
- Enrollments: 25

### Enrollment Constraint Test
I attempted to create a duplicate enrollment for the same student and course. Django rejected the duplicate because of the unique constraint.

### Department PROTECT Test
I attempted to delete a department that already had students. Django prevented the deletion because the Student model uses `on_delete=PROTECT`.

### Data Distribution
- All three enrollment statuses are used.
- At least three students are enrolled in multiple courses.
- At least one course has no enrollments.
- At least three students are inactive and have no enrollments.
- At least three students have profile images.


## Screenshots

### Jazzmin Login
![Login](docs/screenshots/login.png)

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