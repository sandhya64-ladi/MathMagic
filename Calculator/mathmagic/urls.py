from django.contrib import admin
from django.urls import path
from mathmagic import views
 
urlpatterns = [
    path('home/',views.calculator_view,name='index'),
    path('table/', views.table_view, name='table')
]