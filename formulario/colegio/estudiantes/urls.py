from django.urls import path
from . import views

urlpatterns = [
    path('', views.registrar_estudiante, name='registrar_estudiante'),
    path('exito/', views.exito, name='exito'),
]
