from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('create/<slug:slug>/', views.create_order, name='create_order'),
    path('<int:order_id>/', views.order_detail, name='order_detail'),
    path('<int:order_id>/add-update/', views.add_order_update, name='add_update'),
    path('<int:order_id>/update-status/', views.update_order_status, name='update_status'),
    path('my-orders/', views.my_orders, name='my_orders'),
]
