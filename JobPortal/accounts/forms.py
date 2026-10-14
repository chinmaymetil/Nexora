
from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User, CandidateProfile, RecruiterProfile


# Registration Form
class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    phone = forms.CharField(max_length=15, required=False)
    education = forms.CharField(max_length=200, required=False)

    skills = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={
            'rows': 3,
            'class': 'form-control',
            'placeholder': 'Enter your skills'
        })
    )

    resume = forms.FileField(required=False)

    company_name = forms.CharField(max_length=200, required=False)
    designation = forms.CharField(max_length=100, required=False)

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'role',
        ]

    def clean(self):
        cleaned_data = super().clean()
        role = cleaned_data.get('role')

        if role == 'candidate':
            if not cleaned_data.get('education'):
                self.add_error('education', 'Education is required.')

            if not cleaned_data.get('skills'):
                self.add_error('skills', 'Skills are required.')

        elif role == 'recruiter':
            if not cleaned_data.get('company_name'):
                self.add_error(
                    'company_name',
                    'Company name is required.'
                )

        return cleaned_data


# Candidate Profile Update Form
class CandidateProfileForm(forms.ModelForm):
    class Meta:
        model = CandidateProfile
        fields = [
            'phone',
            'education',
            'skills',
            'resume',
        ]

        widgets = {
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number',
            }),

            'education': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your education',
            }),

            'skills': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter your skills',
            }),

            'resume': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': '.pdf',
            }),
        }


# Recruiter Profile Update Form
class RecruiterProfileForm(forms.ModelForm):
    class Meta:
        model = RecruiterProfile
        fields = [
            'company_name',
            'designation',
            'phone',
        ]

        widgets = {
            'company_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter company name',
            }),

            'designation': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter designation',
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number',
            }),
        }
