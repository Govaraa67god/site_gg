from django import forms
from .models import stock , Review
from django.forms import ModelForm



class prodacts_form(ModelForm):
    class Meta:
        model = stock
        fields = '__all__'

class ReviewForm(forms.ModelForm):

    class Meta:
        model = Review
        fields = ['rating', 'comment']