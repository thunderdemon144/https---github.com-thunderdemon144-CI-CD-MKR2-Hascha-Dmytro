from django.test import TestCase
from django.urls import reverse
from .models import Recipe, Category

class RecipeViewsTestCase(TestCase):
    def setUp(self):
        # Створюємо тестові дані
        self.category_1 = Category.objects.create(name="Soup")
        self.category_2 = Category.objects.create(name="Dessert")
        
        # Створимо 12 рецептів для перевірки ліміту у 10 штук на головній
        for i in range(12):
            Recipe.objects.create(
                title=f"Recipe {i}",
                description=f"Description {i}",
                instructions=f"Instructions {i}",
                ingredients=f"Ingredients {i}",
                category=self.category_1 if i % 2 == 0 else self.category_2
            )

    def test_main_view_status_code_and_template(self):
        """Тест перевіряє доступність головної сторінки та шаблон"""
        response = self.client.get(reverse('main'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'main.html')

    def test_main_view_context_limit(self):
        """Тест перевіряє, що на головній сторінці відображається не більше 10 рецептів"""
        response = self.client.get(reverse('main'))
        self.assertIn('recipes', response.context)
        self.assertEqual(len(response.context['recipes']), 10)

    def test_category_detail_view_success(self):
        """Тест перевіряє відображення рецептів конкретної категорії"""
        response = self.client.get(reverse('category_detail', args=[self.category_1.id]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'category_detail.html')
        self.assertEqual(response.context['category'], self.category_1)
        
        # Оскільки у нас 12 рецептів діляться порівну, для першої категорії має бути 6
        self.assertEqual(len(response.context['recipes']), 6)

    def test_category_detail_view_404(self):
        """Тест перевіряє повернення помилки 404, якщо категорії не існує"""
        invalid_id = 999
        response = self.client.get(reverse('category_detail', args=[invalid_id]))
        self.assertEqual(response.status_code, 404)