from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.contrib.auth import get_user_model
from django.forms import ValidationError

User = get_user_model()

class myUserCreationForm(UserCreationForm) : 
    class Meta(UserCreationForm.Meta) :

        fields = ("username" , "email")

    email = forms.CharField(max_length=300)

    def clean_email(self) : 
        email = self.cleaned_data.get("email").strip().lower()

        if User.objects.filter(email=email).exists():
            raise ValidationError("This Email Is Already Taken")
        return email