from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Home page
    path('contact/', views.contact_view, name='contact'),  # Contact form
    path('messages/', views.message_list, name='message_list'),  # View saved messages
    path('messages/', views.message_list, name='message_list'),
]

