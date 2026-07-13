# Generated manually for the demo project.
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Category',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=80, verbose_name='Название')),
                ('slug', models.SlugField(blank=True, max_length=90, unique=True, verbose_name='Slug')),
                ('icon', models.CharField(default='☕', max_length=40, verbose_name='Иконка')),
                ('order', models.PositiveIntegerField(default=0, verbose_name='Порядок')),
            ],
            options={'verbose_name': 'Категория', 'verbose_name_plural': 'Категории', 'ordering': ['order', 'name']},
        ),
        migrations.CreateModel(
            name='Branch',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=120, verbose_name='Название филиала')),
                ('address', models.CharField(max_length=180, verbose_name='Адрес')),
                ('city', models.CharField(default='Грозный', max_length=80, verbose_name='Город')),
                ('working_hours', models.CharField(default='08:00 — 23:00', max_length=80, verbose_name='Время работы')),
                ('phone', models.CharField(blank=True, max_length=30, verbose_name='Телефон')),
                ('map_link', models.URLField(blank=True, verbose_name='Ссылка на карту')),
                ('image_url', models.URLField(blank=True, max_length=500, verbose_name='Фото / ссылка на изображение')),
                ('order', models.PositiveIntegerField(default=0, verbose_name='Порядок')),
            ],
            options={'verbose_name': 'Филиал', 'verbose_name_plural': 'Филиалы', 'ordering': ['order', 'title']},
        ),
        migrations.CreateModel(
            name='Lead',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=80, verbose_name='Имя')),
                ('phone', models.CharField(max_length=30, verbose_name='Телефон')),
                ('message', models.TextField(blank=True, verbose_name='Сообщение')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='Дата заявки')),
            ],
            options={'verbose_name': 'Заявка', 'verbose_name_plural': 'Заявки', 'ordering': ['-created_at']},
        ),
        migrations.CreateModel(
            name='Review',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('author', models.CharField(max_length=80, verbose_name='Имя')),
                ('text', models.TextField(verbose_name='Отзыв')),
                ('rating', models.PositiveSmallIntegerField(default=5, verbose_name='Оценка')),
                ('is_visible', models.BooleanField(default=True, verbose_name='Показывать')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='Дата')),
            ],
            options={'verbose_name': 'Отзыв', 'verbose_name_plural': 'Отзывы', 'ordering': ['-created_at']},
        ),
        migrations.CreateModel(
            name='Dish',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=140, verbose_name='Название')),
                ('description', models.TextField(blank=True, verbose_name='Описание')),
                ('price', models.PositiveIntegerField(verbose_name='Цена, ₽')),
                ('weight', models.CharField(blank=True, max_length=30, verbose_name='Вес/объём')),
                ('image_url', models.URLField(blank=True, max_length=500, verbose_name='Фото / ссылка на изображение')),
                ('is_popular', models.BooleanField(default=False, verbose_name='Популярное')),
                ('is_available', models.BooleanField(default=True, verbose_name='В наличии')),
                ('calories', models.PositiveIntegerField(blank=True, null=True, verbose_name='Ккал')),
                ('order', models.PositiveIntegerField(default=0, verbose_name='Порядок')),
                ('category', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='dishes', to='cafe.category', verbose_name='Категория')),
            ],
            options={'verbose_name': 'Блюдо', 'verbose_name_plural': 'Блюда', 'ordering': ['order', 'title']},
        ),
    ]
