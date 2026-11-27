from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('home', views.index, name='home'),
    path('catalog', views.catalog, name='catalog'),
    path('checkout', views.checkout, name='checkout'),
    path('detail', views.detail, name='detail') # view for book change later example: path('farms/<int:pk>/', views.farm_detail, name='farm_detail')
]