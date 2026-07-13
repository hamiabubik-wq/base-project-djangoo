from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('menu/', views.menu_page, name='menu'),
    path('api/menu/', views.menu_api, name='menu_api'),
    path('api/lead/', views.lead_api, name='lead_api'),
]
