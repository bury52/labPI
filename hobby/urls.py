from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('gallery/', views.gallery, name='gallery'),
    path('api/launches/', views.launches_api, name='launches_api'),
    path('api/launches/add/', views.add_launch_api, name='add_launch_api'),
    path('gallery/<int:pk>/', views.launch_detail, name='launch_detail'),

]