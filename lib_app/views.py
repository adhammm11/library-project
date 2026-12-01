from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q, Count
from .models import Book, Author, Publisher, Student, Checkout
#from .forms import CheckoutForm
from django.contrib import messages


def index(request):
    return render(request, 'index.html')

def checkout(request):
    return render(request, 'checkout.html')

def book_detail(request, isbn):
    book = get_object_or_404(Book, pk=isbn)

    return render(request, 'book_detail.html', context={'book':book})

def catalog(request):
    books = Book.objects.all()

    query = request.GET.get('q', '').strip()
    if query:
        books = books.filter(
            Q(title__icontains=query)
        )

    covers = [
        'images/covers/cover1.jpg',
        'images/covers/cover2.jpg',
        'images/covers/cover3.jpg',
        'images/covers/cover4.jpg',
        'images/covers/cover5.jpg'
    ]

    for index, book in enumerate(books):
        book.cover = covers[index % 5]

    return render(request, 'catalog.html', context={'books': books})