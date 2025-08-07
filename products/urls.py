from django.urls import path
from .views import (
    CategoryListCreateView, CategoryDetailView, TagListCreateView,
    ProductListView, ProductDetailView, ProductCreateView, ProductUpdateView, 
    ProductDeleteView, AdminProductListView, ProductReviewListCreateView, 
    ProductReviewDetailView
)

urlpatterns = [
    # Categories
    path('categories/', CategoryListCreateView.as_view(), name='category-list-create'),
    path('categories/<int:pk>/', CategoryDetailView.as_view(), name='category-detail'),
    
    # Tags
    path('tags/', TagListCreateView.as_view(), name='tag-list-create'),
    
    # Products
    path('', ProductListView.as_view(), name='product-list'),
    path('<int:pk>/', ProductDetailView.as_view(), name='product-detail'),
    path('create/', ProductCreateView.as_view(), name='product-create'),
    path('<int:pk>/update/', ProductUpdateView.as_view(), name='product-update'),
    path('<int:pk>/delete/', ProductDeleteView.as_view(), name='product-delete'),
    
    # Admin products
    path('admin/', AdminProductListView.as_view(), name='admin-product-list'),
    
    # Product reviews
    path('<int:product_id>/reviews/', ProductReviewListCreateView.as_view(), name='product-review-list-create'),
    path('reviews/<int:pk>/', ProductReviewDetailView.as_view(), name='product-review-detail'),
]
