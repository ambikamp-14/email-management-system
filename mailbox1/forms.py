from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Email, Contact


class RegistrationForm(UserCreationForm):

    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(
            attrs={
                'placeholder': 'Enter your email address'
            }
        )
    )

    class Meta:

        model = User

        fields = [
            'username',
            'email',
            'password1',
            'password2',
        ]


class ComposeEmailForm(forms.ModelForm):

    class Meta:

        model = Email

        fields = [
            'recipient',
            'subject',
            'body',
            'category',
        ]

        widgets = {

            'recipient': forms.EmailInput(
                attrs={
                    'placeholder': 'Recipient email'
                }
            ),

            'subject': forms.TextInput(
                attrs={
                    'placeholder': 'Subject'
                }
            ),

            'body': forms.Textarea(
                attrs={
                    'placeholder': 'Write your email...'
                }
            ),

            'category': forms.Select(),
        }


class ContactForm(forms.ModelForm):

    class Meta:

        model = Contact

        fields = [
            'name',
            'email',
            'phone',
            'notes',
        ]