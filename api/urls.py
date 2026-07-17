from django.urls import path, include
from . import views

urlpatterns = [
    path('products/', views.product_list_view, name='product-list'),
    path('products/create/', views.product_create_view, name='product-create'),
    path('products/<int:pk>/delete/', views.product_delete_view, name='product-delete'),
]