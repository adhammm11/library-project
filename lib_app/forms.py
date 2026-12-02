from django import forms
from django.utils import timezone
from .models import Checkout, Student, Book

class CheckoutForm(forms.ModelForm):
    student_id = forms.IntegerField(
        label="Student ID",
        min_value=1,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter student ID',
        }),
    )
    book_isbn = forms.CharField(
        label="Book ISBN",
        max_length=20,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter book ISBN',
        }),
    )

    class Meta:
        model = Checkout
        fields = []  # student/book/date are filled in save()

    def clean_student_id(self):
        student_id = self.cleaned_data['student_id']
        try:
            self.student = Student.objects.get(pk=student_id)
        except Student.DoesNotExist:
            raise forms.ValidationError("No student found with this ID.")
        return student_id

    def clean_book_isbn(self):
        isbn = self.cleaned_data['book_isbn'].strip()
        try:
            self.book = Book.objects.get(pk=isbn)
        except Book.DoesNotExist:
            raise forms.ValidationError("No book found with this ISBN.")
        return isbn

    def save(self, commit=True):
        checkout = super().save(commit=False)
        checkout.student = self.student
        checkout.book = self.book
        checkout.checkout_date = timezone.localdate()
        if commit:
            checkout.save()
        return checkout