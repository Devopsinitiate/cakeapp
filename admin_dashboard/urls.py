from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'admin_dashboard'

urlpatterns = [
    # Authentication
    path('login/', auth_views.LoginView.as_view(template_name='admin_dashboard/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='admin_dashboard:login'), name='logout'),
    
    # Dashboard
    path('', views.dashboard, name='dashboard'),
    
    # Products
    path('products/', views.product_list, name='product_list'),
    path('products/create/', views.product_create, name='product_create'),
    path('products/<int:pk>/edit/', views.product_edit, name='product_edit'),
    path('products/<int:pk>/delete/', views.product_delete, name='product_delete'),
    path('products/<int:pk>/toggle-active/', views.product_toggle_active, name='product_toggle_active'),
    
    # Flavors
    path('flavors/', views.flavor_list, name='flavor_list'),
    path('flavors/create/', views.flavor_create, name='flavor_create'),
    path('flavors/<int:pk>/edit/', views.flavor_edit, name='flavor_edit'),
    path('flavors/<int:pk>/delete/', views.flavor_delete, name='flavor_delete'),
    
    # Orders
    path('orders/', views.order_list, name='order_list'),
    path('orders/<int:pk>/', views.order_detail, name='order_detail'),
]
