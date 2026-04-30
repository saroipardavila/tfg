"""
Definición de rutas del proyecto. Incluye un endpoint sencillo para acceder al 
sistema de recomendación desarrollado.
"""

from django.urls import path
from app import views

urlpatterns = [
    path("recommend/<user_id>/", views.recommend),
]
