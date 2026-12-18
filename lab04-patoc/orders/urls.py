from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('items/<int:item_id>/', views.detail, name='detail'),
    path('items/<int:item_id>/<str:action>/', views.item_action, name='item_action'),
]
