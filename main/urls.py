from django.contrib import admin
from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('documentation/', views.documentation, name='documentation'),
    path('commands/<int:command_id>/', views.command_detail, name='command_detail'),
]
