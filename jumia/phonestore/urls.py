from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('add_phone/', views.index, name='add_phone'),
]