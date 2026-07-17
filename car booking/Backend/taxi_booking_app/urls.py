from django.urls import path
from . import views

urlpatterns = [
    path('customers/', views.customer_list),
    path('customers/add/', views.customer_list),
    path('customers/update/<int:pk>/', views.customer_detail),
    path('customers/delete/<int:pk>/', views.customer_detail),

    path('drivers/', views.driver_list),
    path('drivers/add/', views.driver_list),
    path('drivers/update/<int:pk>/', views.driver_detail),
    path('drivers/delete/<int:pk>/', views.driver_detail),

    path('vehicles/', views.vehicle_list),
    path('vehicles/add/', views.vehicle_list),
    path('vehicles/update/<int:pk>/', views.vehicle_detail),
    path('vehicles/delete/<int:pk>/', views.vehicle_detail),

    path('bookings/', views.booking_list),
    path('bookings/add/', views.booking_list),
    path('bookings/update/<int:pk>/', views.booking_detail),
    path('bookings/delete/<int:pk>/', views.booking_detail),

    path('payments/', views.payment_list),
    path('payments/add/', views.payment_list),
    path('payments/update/<int:pk>/', views.payment_detail),
    path('payments/delete/<int:pk>/', views.payment_detail),
]
