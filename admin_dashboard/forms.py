from django import forms
from products.models import Product, Flavor
from django.core.exceptions import ValidationError

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'category', 'description', 'base_price', 'image', 'available_flavors', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-pink-500 focus:border-transparent',
                'placeholder': 'Enter product name'
            }),
            'category': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-pink-500 focus:border-transparent'
            }),
            'description': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-pink-500 focus:border-transparent',
                'rows': 4,
                'placeholder': 'Enter product description'
            }),
            'base_price': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-pink-500 focus:border-transparent',
                'placeholder': '0.00',
                'step': '0.01'
            }),
            'image': forms.FileInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-pink-500 focus:border-transparent',
                'accept': 'image/*'
            }),
            'available_flavors': forms.CheckboxSelectMultiple(attrs={
                'class': 'form-checkbox text-pink-600 rounded focus:ring-pink-500'
            }),
            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-checkbox text-pink-600 rounded focus:ring-pink-500 h-5 w-5'
            }),
        }
    
    def clean_base_price(self):
        price = self.cleaned_data.get('base_price')
        if price is not None and price <= 0:
            raise ValidationError('Price must be greater than zero.')
        return price


class FlavorForm(forms.ModelForm):
    class Meta:
        model = Flavor
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-pink-500 focus:border-transparent',
                'placeholder': 'Enter flavor name'
            })
        }
    
    def clean_name(self):
        name = self.cleaned_data.get('name')
        if name:
            # Check for duplicate flavor names (case-insensitive)
            qs = Flavor.objects.filter(name__iexact=name)
            if self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise ValidationError('A flavor with this name already exists.')
        return name
