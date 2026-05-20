from django.urls import path
from . import views

urlpatterns = [
    path('', views.login, name='parking_home'),
    path('register/', views.register_vehicle, name='register_vehicle'),
    path('accounts/register/', views.register_user, name='register_user'),
    path('parking_fee/<int:pk>/', views.parking_fee, name='parking_fee'),
    path('sign_out/<int:pk>/', views.sign_out, name='sign_out'),
    path('pay_fee/<int:pk>/', views.pay_fee, name='pay_fee'),
    path('active/', views.active_parkings, name='active_parkings'),
]

