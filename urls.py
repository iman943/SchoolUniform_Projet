from django.urls import path
from . import views

app_name = 'inventory'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('stocks/', views.stock_list, name='stock_list'),
    path('stocks/<int:pk>/', views.product_detail, name='product_detail'),
    path('stocks/add/', views.UniformeCreateView.as_view(), name='uniforme_add'),
    path('stocks/<int:pk>/edit/', views.UniformeUpdateView.as_view(), name='uniforme_edit'),
    path('stocks/<int:pk>/delete/', views.UniformeDeleteView.as_view(), name='uniforme_delete'),
    path('stocks/<int:pk>/increment/', views.increment_stock, name='increment_stock'),
    path('stocks/<int:pk>/decrement/', views.decrement_stock, name='decrement_stock'),
]
