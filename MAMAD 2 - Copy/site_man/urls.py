from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='products'),
    path('about_us', views.about_us, name='about_us'),
    path('stock/<int:pk>/', views.product_detail, name='product_detail'),
    path('search/', views.product_list, name='Search'),
    path('delivery/', views.delivery, name='delivery'),
    path('delete_or_edit', views.product_list_delete_and_edit, name='product_list_delete_and_edit'),

  
    path('products/create/', views.create, name='create'),

    path('delete-product/<int:pk>/', views.a_delete_2, name='delete'),


    path('stock/<int:pk>/edit/', views.edit, name='edit'),


    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),

    path('review/<int:product_id>/', views.add_review, name='add_review'
    ),
]