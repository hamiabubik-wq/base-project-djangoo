from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField('Название', max_length=80)
    slug = models.SlugField('Slug', max_length=90, unique=True, blank=True)
    icon = models.CharField('Иконка', max_length=40, default='☕')
    order = models.PositiveIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['order', 'name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name, allow_unicode=True)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Dish(models.Model):
    category = models.ForeignKey(Category, verbose_name='Категория', related_name='dishes', on_delete=models.CASCADE)
    title = models.CharField('Название', max_length=140)
    description = models.TextField('Описание', blank=True)
    price = models.PositiveIntegerField('Цена, ₽')
    weight = models.CharField('Вес/объём', max_length=30, blank=True)
    image_url = models.URLField('Фото / ссылка на изображение', max_length=500, blank=True)
    is_popular = models.BooleanField('Популярное', default=False)
    is_available = models.BooleanField('В наличии', default=True)
    calories = models.PositiveIntegerField('Ккал', null=True, blank=True)
    order = models.PositiveIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Блюдо'
        verbose_name_plural = 'Блюда'
        ordering = ['order', 'title']

    def __str__(self):
        return self.title


class Branch(models.Model):
    title = models.CharField('Название филиала', max_length=120)
    address = models.CharField('Адрес', max_length=180)
    city = models.CharField('Город', max_length=80, default='Грозный')
    working_hours = models.CharField('Время работы', max_length=80, default='08:00 — 23:00')
    phone = models.CharField('Телефон', max_length=30, blank=True)
    map_link = models.URLField('Ссылка на карту', blank=True)
    image_url = models.URLField('Фото / ссылка на изображение', max_length=500, blank=True)
    order = models.PositiveIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Филиал'
        verbose_name_plural = 'Филиалы'
        ordering = ['order', 'title']

    def __str__(self):
        return self.address


class Review(models.Model):
    author = models.CharField('Имя', max_length=80)
    text = models.TextField('Отзыв')
    rating = models.PositiveSmallIntegerField('Оценка', default=5)
    is_visible = models.BooleanField('Показывать', default=True)
    created_at = models.DateTimeField('Дата', auto_now_add=True)

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.author} — {self.rating}/5'


class Lead(models.Model):
    name = models.CharField('Имя', max_length=80)
    phone = models.CharField('Телефон', max_length=30)
    message = models.TextField('Сообщение', blank=True)
    created_at = models.DateTimeField('Дата заявки', auto_now_add=True)

    class Meta:
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} — {self.phone}'



class GalleryImage(models.Model):
    title = models.CharField('Название', max_length=120)
    image_url = models.URLField('Ссылка на фото', max_length=500)
    order = models.PositiveIntegerField('Порядок', default=0)
    is_visible = models.BooleanField('Показывать', default=True)

    class Meta:
        verbose_name = 'Фото галереи'
        verbose_name_plural = 'Галерея'
        ordering = ['order', 'title']

    def __str__(self):
        return self.title