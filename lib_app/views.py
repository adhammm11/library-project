from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q, Count
from .models import Book, Author, Publisher, Student, Checkout
#from .forms import CheckoutForm
from django.contrib import messages


def index(request):
    return render(request, 'index.html')

def catalog(request):
    books = Book.objects.all()
    return render(request, 'catalog.html', context={'books':books})

def checkout(request):
    return render(request, 'checkout.html')

def book_detail(request, isbn):
    book = get_object_or_404(Book, pk=isbn)
    return render(request, 'book_detail.html', context={'book':book})

