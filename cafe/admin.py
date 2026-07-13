from django.contrib import admin
from .models import Branch, Category, Dish, Lead, Review, GalleryImage


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'order')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('order',)


@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'price', 'weight', 'is_popular', 'is_available', 'order')
    list_filter = ('category', 'is_popular', 'is_available')
    search_fields = ('title', 'description')
    list_editable = ('price', 'is_popular', 'is_available', 'order')


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ('title', 'address', 'city', 'working_hours', 'order')
    search_fields = ('title', 'address', 'city')
    list_editable = ('order',)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('author', 'rating', 'is_visible', 'created_at')
    list_filter = ('rating', 'is_visible')
    search_fields = ('author', 'text')


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'created_at')
    search_fields = ('name', 'phone', 'message')


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_visible')
    list_editable = ('order', 'is_visible')
    search_fields = ('title',)