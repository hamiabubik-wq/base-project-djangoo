import json

from django.test import TestCase
from django.urls import reverse

from .models import Branch, Category, Dish, GalleryImage, Lead, Review


class CafeProjectTests(TestCase):
    def setUp(self):
        self.breakfast = Category.objects.create(name='Завтраки', slug='breakfast', icon='🍳', order=1)
        self.coffee = Category.objects.create(name='Кофе', slug='coffee', icon='☕', order=2)
        self.popular_dish = Dish.objects.create(
            category=self.breakfast,
            title='Чеченский завтрак',
            description='Яичница, лепёшка и свежие овощи',
            price=550,
            weight='350 г',
            is_popular=True,
            is_available=True,
        )
        Dish.objects.create(
            category=self.coffee,
            title='Скрытый латте',
            description='Нет в наличии',
            price=250,
            is_available=False,
        )
        Branch.objects.create(title='Base Центр', address='пр. Эсамбаева, 9', order=1)
        Review.objects.create(author='Гость', text='Отличное место', rating=5, is_visible=True)
        GalleryImage.objects.create(title='Интерьер', image_url='https://example.com/interior.jpg', order=1)

    def test_home_page_returns_200(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Популярные блюда')

    def test_menu_page_returns_200(self):
        response = self.client.get(reverse('menu'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Меню Base')

    def test_menu_api_returns_available_dishes_only(self):
        response = self.client.get(reverse('menu_api'))
        self.assertEqual(response.status_code, 200)
        titles = [item['title'] for item in response.json()['items']]
        self.assertIn('Чеченский завтрак', titles)
        self.assertNotIn('Скрытый латте', titles)

    def test_menu_api_filters_by_category(self):
        response = self.client.get(reverse('menu_api'), {'category': 'breakfast'})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(all(item['category_slug'] == 'breakfast' for item in response.json()['items']))

    def test_menu_api_search_works(self):
        response = self.client.get(reverse('menu_api'), {'q': 'чеченский'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['items'][0]['title'], 'Чеченский завтрак')

    def test_lead_api_creates_lead(self):
        response = self.client.post(
            reverse('lead_api'),
            data=json.dumps({'name': 'Абубакар', 'phone': '+79990000000', 'message': 'Тест'}),
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 201)
        self.assertTrue(Lead.objects.filter(name='Абубакар').exists())

    def test_lead_api_validates_required_fields(self):
        response = self.client.post(reverse('lead_api'), data=json.dumps({'name': ''}), content_type='application/json')
        self.assertEqual(response.status_code, 400)
