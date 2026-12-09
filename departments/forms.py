
from django import forms
from .models import Department


class DepartmentForm(forms.ModelForm):

    class Meta:
        model = Department

        fields = [
            "name",
            "code",
            "description",
        ]

        widgets = {
            "name": forms.TextInput(attrs={
                "class": "w-full rounded-lg border border-gray-300 px-4 py-2",
                "placeholder": "Enter department name",
            }),

            "code": forms.TextInput(attrs={
                "class": "w-full rounded-lg border border-gray-300 px-4 py-2",
                "placeholder": "Enter department code",
            }),

            "description": forms.Textarea(attrs={
                "class": "w-full rounded-lg border border-gray-300 px-4 py-2",
                "placeholder": "Enter department description",
                "rows": 4,
            }),
        }
