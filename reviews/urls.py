from django.urls import path
from . import views

app_name = 'reviews'

urlpatterns = [
    path('create/<int:order_id>/', views.create_review, name='create_review'),
    path('service/<slug:slug>/', views.service_reviews, name='service_reviews'),
]
