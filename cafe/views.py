import json

from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from .models import Branch, Category, Dish, GalleryImage, Lead, Review


def home(request):
    categories = Category.objects.all()
    popular_dishes = Dish.objects.filter(is_available=True, is_popular=True).select_related('category')[:8]
    branches = Branch.objects.all()[:3]
    reviews = Review.objects.filter(is_visible=True)[:6]
    gallery_images = GalleryImage.objects.filter(is_visible=True)[:6]
    context = {
        'categories': categories,
        'popular_dishes': popular_dishes,
        'branches': branches,
        'reviews': reviews,
        'gallery_images': gallery_images,
    }
    return render(request, 'cafe/index.html', context)


def menu_page(request):
    categories = Category.objects.prefetch_related('dishes')
    return render(request, 'cafe/menu.html', {'categories': categories})


def menu_api(request):
    category_slug = request.GET.get('category')
    q = request.GET.get('q', '').strip()
    dishes = Dish.objects.filter(is_available=True).select_related('category')

    if category_slug and category_slug != 'all':
        dishes = dishes.filter(category__slug=category_slug)
    q_casefold = q.casefold()

    data = [
        {
            'id': dish.id,
            'title': dish.title,
            'category': dish.category.name,
            'category_slug': dish.category.slug,
            'description': dish.description,
            'price': dish.price,
            'weight': dish.weight,
            'is_popular': dish.is_popular,
            'image': dish.image_url,
        }
        for dish in dishes
        if not q_casefold or q_casefold in dish.title.casefold() or q_casefold in dish.description.casefold()
    ]
    return JsonResponse({'items': data})


@require_POST
def lead_api(request):
    try:
        payload = json.loads(request.body.decode('utf-8') or '{}')
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Некорректный JSON.'}, status=400)

    name = str(payload.get('name', '')).strip()
    phone = str(payload.get('phone', '')).strip()
    message = str(payload.get('message', '')).strip()

    if not name or not phone:
        return JsonResponse({'error': 'Укажите имя и телефон.'}, status=400)

    Lead.objects.create(name=name, phone=phone, message=message)
    return JsonResponse({'ok': True, 'message': 'Заявка сохранена.'}, status=201)
