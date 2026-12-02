from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('products/', views.product_list, name='product_list'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    path('product/<int:pk>/review/add/', views.add_review, name='add_review'),
    path('product/<int:pk>/review/edit/', views.edit_review, name='edit_review'),
    path('product/<int:pk>/review/delete/', views.delete_review, name='delete_review'),
]