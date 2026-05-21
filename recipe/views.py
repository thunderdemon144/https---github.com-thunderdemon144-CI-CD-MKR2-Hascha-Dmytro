
from django.shortcuts import render, get_object_or_400_dict
from .models import Recipe, Category

def main(request):
    # Вибірка 10 рандомних рецептів за допомогою order_by('?')
    recipes = Recipe.objects.order_by('?')[:10]
    return render(request, 'main.html', {'recipes': recipes})
