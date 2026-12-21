# Week 3 – Final Testing Report

**Project:** Student Management System  
**Testing date:** 2026-12-21  
**Framework:** Django

## Manual Testing Checklist

| No. | Check | What to test | Result | Notes |
|---|---|---|---|---|
| 1 | All URLs work | Open every navbar/sidebar link and test an unknown student ID such as `/students/9999/`. | Pending | |
| 2 | CRUD operations | Create, view, edit and delete one student, department, course and enrollment. | Pending | |
| 3 | ForeignKey relationships | Test department deletion with students, student deletion with enrollments, and course deletion with enrollments. | Pending | |
| 4 | Form validation | Submit empty forms, duplicate email/roll number/course code, invalid phone/date, duplicate enrollment and inactive student enrollment. | Pending | |
| 5 | Profile image uploads | Create and edit a student with a JPG/PNG image. Edit again without uploading a new image. | Pending | |
| 6 | Static files | Test static files with `DEBUG=False` and `collectstatic`, then restore `DEBUG=True`. | Pending | |
| 7 | Pagination | Test `?page=abc`, `?page=0` and `?page=999` on student and course lists. | Pending | |
| 8 | Search and filters | Combine search, department, status and sorting. Navigate to page 2 and verify parameters remain. | Pending | |
| 9 | Delete confirmation | Open a delete URL using GET, then test deletion using the confirmation form. | Pending | |
| 10 | Browser and server errors | Check browser DevTools Console and the Django terminal on every major page. | Pending | |

## Django Commands

Run these commands and record their results:

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
```

## Code Review Checklist

- [ ] No unused imports.
- [ ] No unnecessary commented-out code.
- [ ] No leftover debug `print()` statements.
- [ ] No N+1 queries on list pages.
- [ ] No hard-coded URLs in templates; use `{% url %}` and `{% static %}`.
- [ ] Every form contains `{% csrf_token %}`.
- [ ] Every delete operation is POST-only.
- [ ] Object lookups use `get_object_or_404()` where appropriate.
- [ ] Consistent naming conventions.
- [ ] All three weeks' features work together.

## Final Notes

Record any failed tests, the fixes applied, and the final verification results here.