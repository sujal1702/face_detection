from django import forms
from .models import Student

class ImageUploadForm(forms.Form):
    image = forms.ImageField()
