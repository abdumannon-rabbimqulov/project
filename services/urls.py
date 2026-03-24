from django.urls import path
from . import views

app_name = 'services'

urlpatterns = [
    path('', views.home, name='home'),
    path('services/', views.service_list, name='service_list'),
    path('service/<slug:slug>/', views.service_detail, name='service_detail'),
    path('create-service/', views.create_service, name='create_service'),
    path('edit-service/<slug:slug>/', views.edit_service, name='edit_service'),
    path('delete-service/<slug:slug>/', views.delete_service, name='delete_service'),
    path('upload-image/<slug:slug>/', views.upload_service_image, name='upload_image'),
]
