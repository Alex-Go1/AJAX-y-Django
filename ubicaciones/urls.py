from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('municipios/', views.obtener_municipios, name='obtener_municipios'),
]
