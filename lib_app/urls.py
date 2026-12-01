# URLs file for the application
# each one goes to a view function
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('home/', views.index, name='home'),
    path('catalog/', views.catalog, name='catalog'),
    path('checkout/', views.checkout, name='checkout'),
    path('catalog/books/<int:isbn>/', views.book_detail, name='book_detail'), # book_detail link
]

