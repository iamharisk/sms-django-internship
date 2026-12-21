from django import forms
from .models import Department


INPUT_CLASS = (
    "w-full rounded-lg border border-gray-300 px-4 py-2"
)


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
                "class": INPUT_CLASS,
                "placeholder": "Enter department name",
            }),

            "code": forms.TextInput(attrs={
                "class": INPUT_CLASS,
                "placeholder": "Enter department code",
            }),

            "description": forms.Textarea(attrs={
                "class": INPUT_CLASS,
                "placeholder": "Enter department description",
                "rows": 4,
            }),
        }

    def clean_name(self):
        name = self.cleaned_data["name"].strip()

        existing = Department.objects.filter(name__iexact=name)

        if self.instance.pk:
            existing = existing.exclude(pk=self.instance.pk)

        if existing.exists():
            raise forms.ValidationError(
                "A department with this name already exists."
            )

        return name

    def clean_code(self):
        code = self.cleaned_data["code"].strip()

        existing = Department.objects.filter(code__iexact=code)

        if self.instance.pk:
            existing = existing.exclude(pk=self.instance.pk)

        if existing.exists():
            raise forms.ValidationError(
                "A department with this code already exists."
            )

        return code