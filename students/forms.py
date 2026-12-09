
from django import forms
from .models import Student
from departments.models import Department

class StudentForm(forms.ModelForm):

    class Meta:
        model = Student

        fields = [
            "full_name",
            "email",
            "roll_number",
            "department",
            "date_of_birth",
            "phone",
            "profile_image",
            "is_active",
        ]

        widgets = {
            "full_name": forms.TextInput(attrs={
                "class": "w-full rounded-lg border border-gray-300 px-4 py-2",
                "placeholder": "Enter full name",
            }),

            "email": forms.EmailInput(attrs={
                "class": "w-full rounded-lg border border-gray-300 px-4 py-2",
                "placeholder": "Enter email address",
            }),

            "roll_number": forms.TextInput(attrs={
                "class": "w-full rounded-lg border border-gray-300 px-4 py-2",
                "placeholder": "Enter roll number",
            }),

            "department": forms.Select(attrs={
                "class": "w-full rounded-lg border border-gray-300 px-4 py-2",
            }),

            "date_of_birth": forms.DateInput(attrs={
                "type": "date",
                "class": "w-full rounded-lg border border-gray-300 px-4 py-2",
            }),

            "phone": forms.TextInput(attrs={
                "class": "w-full rounded-lg border border-gray-300 px-4 py-2",
                "placeholder": "Enter phone number",
            }),

            "profile_image": forms.ClearableFileInput(attrs={
                "class": "w-full rounded-lg border border-gray-300 px-4 py-2",
            }),

            "is_active": forms.CheckboxInput(attrs={
                "class": "h-4 w-4 rounded",
            }),
        }



class StudentSearchForm(forms.Form):

    STATUS_CHOICES = [
        ("", "All statuses"),
        ("active", "Active"),
        ("inactive", "Inactive"),
    ]

    INPUT = (
        "w-full rounded-lg border border-gray-300 px-4 py-2"
    )

    q = forms.CharField(
        required=False,
        max_length=100,
        label="Search",
        widget=forms.TextInput(attrs={
            "class": INPUT,
            "placeholder": "Name, email or roll number",
        }),
    )

    department = forms.ModelChoiceField(
        queryset=Department.objects.order_by("name"),
        required=False,
        empty_label="All departments",
        widget=forms.Select(attrs={
            "class": INPUT,
        }),
    )

    status = forms.ChoiceField(
        choices=STATUS_CHOICES,
        required=False,
        widget=forms.Select(attrs={
            "class": INPUT,
        }),
    )

    def clean_q(self):
        return self.cleaned_data["q"].strip()
