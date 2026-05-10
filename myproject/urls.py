from django.urls import path
from . import views

urlpatterns = [
    path('song/', views.song_en),
    path('song/fr/', views.song_fr),
    path('song/de/', views.song_de),
    path('song/es/', views.song_es),
    path('car/', views.home),
    path('car/toyota/', views.toyota),
    path('car/honda/', views.honda),
    path('car/renault/', views.renault),
    path('day/', views.current_day),
    path('headphones/', views.headphones),
]