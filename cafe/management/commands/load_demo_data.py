from django.core.management.base import BaseCommand
from cafe.models import Branch, Category, Dish, GalleryImage, Review


class Command(BaseCommand):
    help = 'Создает демо-данные для сайта Base CafeBakery'

    def handle(self, *args, **options):
        Category.objects.all().delete()
        Branch.objects.all().delete()
        Review.objects.all().delete()
        GalleryImage.objects.all().delete()

        data = [
            ('Завтраки', '🍳'), ('Выпечка', '🥐'), ('Кофе', '☕'),
            ('Напитки', '🥤'), ('Паста', '🍝'), ('Салаты', '🥗'), ('Основные блюда', '🍽️')
        ]
        categories = {}
        for index, (name, icon) in enumerate(data):
            categories[name] = Category.objects.create(name=name, icon=icon, order=index)

        dishes = [
            ('Завтраки', 'Чеченский завтрак', 'Яичница, лепёшка с творогом, халва и свежие овощи', 550, '350 г', True),
            ('Выпечка', 'Круассан с лососем и авокадо', 'Сливочный сыр, лосось, авокадо, руккола', 450, '180 г', True),
            ('Паста', 'Паста с креветками в сливочном соусе', 'Креветки, сливки, пармезан и свежая зелень', 550, '300 г', True),
            ('Кофе', 'Латте солёная карамель', 'Нежный латте с карамелью и морской солью', 250, '300 мл', True),
            ('Завтраки', 'Омлет с томатами и зеленью', 'Подаётся с салатом и цельнозерновым хлебом', 350, '250 г', True),
            ('Салаты', 'Салат с курицей и авокадо', 'Микс салата, курица, авокадо, томаты черри', 420, '260 г', False),
            ('Напитки', 'Айс-матча', 'Холодная матча на молоке с мягким вкусом', 290, '350 мл', False),
            ('Основные блюда', 'Курица в сливочном соусе', 'Нежное филе, соус, гарнир и зелень', 620, '360 г', False),
        ]
        for index, (cat, title, desc, price, weight, popular) in enumerate(dishes):
            Dish.objects.create(category=categories[cat], title=title, description=desc, price=price, weight=weight, is_popular=popular, order=index)

        branches = [
            ('Base Эсамбаева', 'пр. Эсамбаева, 9'),
            ('Base Путина 19', 'пр. Путина, 19'),
            ('Base Путина 3', 'пр. Путина, 3'),
        ]
        for index, (title, address) in enumerate(branches):
            Branch.objects.create(title=title, address=address, order=index)

        gallery = [
            ('Наш лучший бариста', 'https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?auto=format&fit=crop&w=1200&q=85'),
            ('Авторский кофе', 'https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?auto=format&fit=crop&w=1200&q=85'),
            ('Атмосфера кофейни', 'https://images.unsplash.com/photo-1554118811-1e0d58224f24?auto=format&fit=crop&w=1200&q=85'),
        ]
        for index, (title, image_url) in enumerate(gallery):
            GalleryImage.objects.create(title=title, image_url=image_url, order=index)

        Review.objects.create(author='Амина', rating=5, text='Очень уютное место, завтраки вкусные, кофе стабильный.')
        Review.objects.create(author='Магомед', rating=5, text='Красивый интерьер и хорошее обслуживание. Приятно приходить утром.')
        Review.objects.create(author='Зарема', rating=5, text='Выпечка свежая, меню выглядит аккуратно, атмосфера спокойная.')

        self.stdout.write(self.style.SUCCESS('Демо-данные успешно созданы.'))
