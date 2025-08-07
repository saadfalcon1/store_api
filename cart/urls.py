from django.urls import path
from .views import (
    CartView, CartItemCreateView, CartItemUpdateView, 
    CartItemDeleteView, clear_cart
)

urlpatterns = [
    path('', CartView.as_view(), name='cart-detail'),
    path('add/', CartItemCreateView.as_view(), name='cart-add-item'),
    path('items/<int:pk>/update/', CartItemUpdateView.as_view(), name='cart-update-item'),
    path('items/<int:pk>/delete/', CartItemDeleteView.as_view(), name='cart-delete-item'),
    path('clear/', clear_cart, name='cart-clear'),
]
