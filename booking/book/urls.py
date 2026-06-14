from django.urls import path
from .import views


urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('add_counselor/', views.add_counselor, name='add_counselor'),
    path('views/', views.views_list, name='views'),  
    path('edit_counselor/<int:counselor_id>/', views.edit_counselor, name='edit_counselor'),
    path('delete_counselor/<int:counselor_id>/', views.delete_counselor, name='delete_counselor'),
    path('feedback/', views.feedback, name='feedback'),
    path('sessions/', views.sessions, name='sessions'),
    path('dashboard/', views.dashboard, name='dashboard'),
    ]