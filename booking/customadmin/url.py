# myapp/urls.py
from django.urls import path
from . import views

urlpatterns = [

    path('login/', views.admin_login, name='admin_login'),
    path('logout/', views.admin_logout, name='admin_logout'),

    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),

    path('tours/', views.manage_tours, name='manage_tours'),
    path('tourists/', views.manage_tourists, name='manage_tourists'),
    path('bookings/', views.manage_bookings, name='manage_bookings'),
    path('hotels/', views.manage_hotels, name='manage_hotels'),
    path('payments/', views.manage_payments, name='manage_payments'),
]