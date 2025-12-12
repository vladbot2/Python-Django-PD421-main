from django.urls import path
from .views import show_categories, add_category

urlpatterns = [
    path('', show_categories, name='show_categories'),
    path('add/', add_category, name='add_category'),
]
