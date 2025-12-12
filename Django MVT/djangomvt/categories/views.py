from django.shortcuts import render, redirect
from django.utils.text import slugify
from unidecode import unidecode
from .models import Category

def show_categories(request):
    categories = Category.objects.all()
    return render(request, 'categories.html', {'categories': categories})


def add_category(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        image = request.FILES.get('image')
        is_active = bool(request.POST.get('is_active'))

        if name and description and image:
            slug = slugify(unidecode(name))

            Category.objects.create(
                name=name,
                slug=slug,
                description=description,
                is_active=is_active,
                image=image
            )

            return redirect('show_categories')

    return render(request, 'add_category.html')
