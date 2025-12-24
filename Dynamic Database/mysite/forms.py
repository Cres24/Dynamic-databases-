from django import forms
from .models import Product  # Import the model instead

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'details']  # Make sure these match your model