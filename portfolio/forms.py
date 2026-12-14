from django import forms

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "message"]
        error_messages = {
            "name": {"required": "Please enter your name."},
            "email": {
                "required": "Please enter your email.",
                "invalid": "Please enter a valid email address.",
            },
            "message": {"required": "Please enter a message."},
        }
