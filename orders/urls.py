from django.urls import path
from .views import (
    OrderListView, OrderDetailView, OrderCreateView,
    AdminOrderListView, AdminOrderStatusUpdateView
)

urlpatterns = [
    path('', OrderListView.as_view(), name='order-list'),
    path('<int:pk>/', OrderDetailView.as_view(), name='order-detail'),
    path('create/', OrderCreateView.as_view(), name='order-create'),
    
    # Admin endpoints
    path('admin/', AdminOrderListView.as_view(), name='admin-order-list'),
    path('admin/<int:pk>/status/', AdminOrderStatusUpdateView.as_view(), name='admin-order-status-update'),
]
