from django.urls import path
from .views import (
    CategoryListAPIView,
    CategoryRetrieveAPIView,
    ProductListAPIView,
    ProductRetrieveAPIView,
    ProductByCategoryAPIView,
)

app_name = 'catalog'

urlpatterns = [
    # Category URLs
    path('categories/', CategoryListAPIView.as_view(), name='category-list'),
    path('categories/<slug:slug>/', CategoryRetrieveAPIView.as_view(), name='category-detail'),
    
    # Product URLs
    path('products/', ProductListAPIView.as_view(), name='product-list'),
    path('products/<slug:slug>/', ProductRetrieveAPIView.as_view(), name='product-detail'),
    
    # Products by category
    path('categories/<slug:category_slug>/products/', ProductByCategoryAPIView.as_view(), name='products-by-category'),
]