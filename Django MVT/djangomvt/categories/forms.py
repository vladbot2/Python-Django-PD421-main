from django import forms
from .models import Category
from django.utils.text import slugify

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'slug', 'description', 'is_active', 'image']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Назва категорії'}),
            'slug': forms.TextInput(attrs={'placeholder': 'slug-category'}),
            'description': forms.Textarea(attrs={'rows': 3}),
        }

    def clean_slug(self):
        slug = self.cleaned_data.get('slug')
        if not slug:
            name = self.cleaned_data.get('name')
            slug = slugify(name)
        return slug
