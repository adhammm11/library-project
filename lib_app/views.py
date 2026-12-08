from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q, Count
from .models import Book, Author, Publisher, Student, Checkout, Waitlist
from .forms import CheckoutForm, ReturnForm
from django.contrib import messages
from django import forms


def index(request):
    return render(request, 'index.html')


def book_detail(request, isbn):
    book = get_object_or_404(Book, pk=isbn)

    # ============= Marawan Feature C ==================
    if request.method == "POST":
        student_id = request.POST.get("student_id")

        if student_id:

            # Check if student is already on waitlist
            exists = Waitlist.objects.filter(
                book=book,
                student_id=student_id
            ).exists()

            if not exists:

                # Add student to waitlist queue
                Waitlist.objects.create(
                    book=book,
                    student_id=student_id
                )

                # Success message
                messages.success(
                    request,
                    "You have been added to the waitlist!"
                )

            else:

                # Duplicate warning
                messages.warning(
                    request,
                    "You are already on the waitlist."
                )

            return redirect('book_detail', isbn=isbn)

    return render(
        request,
        'book_detail.html',
        context={'book': book}
    )
    
#===========================================================



def catalog(request):
    books = Book.objects.all()

    # Existing Search Feature
    query = request.GET.get('q', '').strip()
    if query:
        books = books.filter(
            Q(title__icontains=query)
        )

    # ========== Abdullah's Custom Feature A ==========

    # Filter books by Category
    category = request.GET.get('category', '').strip()
    if category:
        books = books.filter(category=category)

    # Filter books by Maximum Publication Year
    max_year = request.GET.get('max_year', '').strip()
    if max_year:
        try:
            max_year = int(max_year)
            books = books.filter(publish_year__lte=max_year)
        except ValueError:
            max_year = ''

    # Get all available book categories
    categories = Book.objects.values_list(
        'category', flat=True
    ).distinct().order_by('category')

    # =================================================

    covers = [
        'images/covers/cover1.jpg',
        'images/covers/cover2.jpg',
        'images/covers/cover3.jpg',
        'images/covers/cover4.jpg',
        'images/covers/cover5.jpg'
    ]

    for index, book in enumerate(books):
        book.cover = covers[index % 5]

    return render(request, 'catalog.html', context={
        'books': books,
        'query': query,
        'categories': categories,
        'selected_category': category,
        'max_year': max_year,
    })


def checkout(request):
    checkout_form = CheckoutForm(prefix='checkout')
    return_form = ReturnForm(prefix='return')

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'checkout': 
            checkout_form = CheckoutForm(request.POST, prefix='checkout') 
            if checkout_form.is_valid():
                try: 
                    checkout_form.save()
                except forms.ValidationError as e: # like "catch" 
                    checkout_form.add_error('book_isbn', e)
                else:
                    messages.success(request, "Book checked out successfully!")
                    return redirect('checkout')

        #=========Adham's custom feature D============
        elif action == 'return':
            return_form = ReturnForm(request.POST, prefix='return')
            if return_form.is_valid():
                try:
                    return_form.save()
                except forms.ValidationError as e:
                    return_form.add_error(None, e)
                else:
                    messages.success(request, "Book returned successfully!")
                    return redirect('checkout')
        #===============================================

    return render(request, 'checkout.html', {
        'form': checkout_form,
        'return_form': return_form,
    })
