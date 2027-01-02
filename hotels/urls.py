from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_hotel, name='register_hotel'),
    path('dashboard/', views.hotel_dashboard, name='hotel_dashboard'),

    path('Test-dashboard/', views.testing_dashboard, name='testing_dashboard'),

    path('edit/<int:hotel_id>/', views.edit_hotel, name='edit_hotel'),
    path('delete/<int:hotel_id>/', views.delete_hotel, name='delete_hotel')

]