from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('equipment/', views.equipment, name='equipment'),
    path('projects/', views.projects, name='projects'),
    path('contact/', views.contact, name='contact'),
    path('quote/', views.quote, name='quote'),
]