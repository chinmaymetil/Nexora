from django import forms
from .models import Job


class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = [
            'title',
            'company_name',
            'description',
            'location',
            'salary',
            'job_type',
            'skills_required',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter job title'
            }),
            'company_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter company name'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter job description'
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter job location'
            }),
            'salary': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter salary'
            }),
            'job_type': forms.Select(
                choices=[
                    ('Full-time', 'Full-time'),
                    ('Part-time', 'Part-time'),
                    ('Internship', 'Internship'),
                    ('Contract', 'Contract'),
                ],
                attrs={'class': 'form-select'}
            ),
            'skills_required': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Python, Django, SQL, etc.'
            }),
        }
