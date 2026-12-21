from django import forms
from students.models import Student
from .models import Enrollment, Course


INPUT_CLASS = (
    "w-full rounded-lg border border-gray-300 px-4 py-2"
)


class CourseForm(forms.ModelForm):

    class Meta:
        model = Course

        fields = [
            "title",
            "code",
            "department",
            "description",
            "credit_hours",
        ]

        widgets = {
            "title": forms.TextInput(attrs={
                "class": INPUT_CLASS,
                "placeholder": "Enter course title",
            }),

            "code": forms.TextInput(attrs={
                "class": INPUT_CLASS,
                "placeholder": "Enter course code",
            }),

            "department": forms.Select(attrs={
                "class": INPUT_CLASS,
            }),

            "description": forms.Textarea(attrs={
                "class": INPUT_CLASS,
                "placeholder": "Enter course description",
                "rows": 4,
            }),

            "credit_hours": forms.NumberInput(attrs={
                "class": INPUT_CLASS,
                "min": 1,
                "max": 6,
            }),
        }

    def clean_code(self):
        code = self.cleaned_data["code"].strip()

        existing = Course.objects.filter(code__iexact=code)

        if self.instance.pk:
            existing = existing.exclude(pk=self.instance.pk)

        if existing.exists():
            raise forms.ValidationError(
                "A course with this code already exists."
            )

        return code

    def clean_credit_hours(self):
        credit_hours = self.cleaned_data["credit_hours"]

        if not 1 <= credit_hours <= 6:
            raise forms.ValidationError(
                "Credit hours must be between 1 and 6."
            )

        return credit_hours

from django import forms
from students.models import Student
from .models import Enrollment, Course


class EnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = ["student", "course", "status"]
        widgets = {
            "student": forms.Select(attrs={
                "class": "w-full rounded-lg border border-gray-300 px-4 py-2"
            }),
            "course": forms.Select(attrs={
                "class": "w-full rounded-lg border border-gray-300 px-4 py-2"
            }),
            "status": forms.Select(attrs={
                "class": "w-full rounded-lg border border-gray-300 px-4 py-2"
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Only active students can be selected.
        self.fields["student"].queryset = Student.objects.filter(
            is_active=True
        ).order_by("full_name")

        self.fields["course"].queryset = Course.objects.select_related(
            "department"
        ).order_by("title")

    def clean(self):
        cleaned_data = super().clean()
        student = cleaned_data.get("student")
        course = cleaned_data.get("course")

        if student and course:
            existing = Enrollment.objects.filter(
                student=student,
                course=course
            )

            if self.instance.pk:
                existing = existing.exclude(pk=self.instance.pk)

            if existing.exists():
                raise forms.ValidationError(
                    "This student is already enrolled in this course."
                )

        return cleaned_data