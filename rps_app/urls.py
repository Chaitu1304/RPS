from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('start/', views.start_game, name='start_game'),
    path('result/', views.result, name='result'),
    path('reset/', views.reset, name='reset'),


]
