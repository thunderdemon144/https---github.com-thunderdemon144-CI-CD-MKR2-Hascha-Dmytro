
from django.shortcuts import render, get_object_or_400_dict
from .models import Recipe, Category

def main(request):
    # Вибірка 10 рандомних рецептів за допомогою order_by('?')
    recipes = Recipe.objects.order_by('?')[:10]
    return render(request, 'main.html', {'recipes': recipes})

def category_detail(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    recipes = category.categories.all()
    return render(request, 'category_detail.html', {
        'category': category,
        'recipes': recipes
    })