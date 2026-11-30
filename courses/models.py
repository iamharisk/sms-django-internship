from django.db import models

# Create your models here.

from departments.models import Department


class Course(models.Model):
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(max_length=150)
    code = models.CharField(max_length=20, unique=True)

    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name="courses"
    )

    description = models.TextField(blank=True)
    credit_hours = models.PositiveIntegerField(default=3)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.code} - {self.title}"
