from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q, Count
from .models import Book, Author, Publisher, Student, Checkout
from .forms import CheckoutForm
from django.contrib import messages


def index(request):
    return render(request, 'index.html')

def catalog(request):
    return render(request, 'catalog.html')

def checkout(request):
    return render(request, 'checkout-form.html')

def book_detail(request):
    return render(request, 'book_detail.html')