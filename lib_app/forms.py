import secrets  # for the random id
from django import forms
from django.db import transaction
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
        fields = []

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

        if not self.book.isavailable:
            raise forms.ValidationError("This book is already checked out.")
        return isbn

    def _generate_unique_id(self):
        # Generates a random 9-digit integer (between 100,000,000 and 999,999,999)
        while True:
            new_id = secrets.randbelow(900_000_000) + 100_000_000
            if not Checkout.objects.filter(pk=new_id).exists():
                return new_id

    def save(self, commit=True):
        checkout = super().save(commit=False)
        checkout.student = self.student
        checkout.book = self.book
        checkout.checkout_date = timezone.localdate()

        if not checkout.id:  # Only generate an ID if creating a new record
            checkout.id = self._generate_unique_id()

        if commit:
            with transaction.atomic():
                # Atomic "UPDATE ... WHERE isavailable = true" so two people
                # can't check out the same book at the same time.
                updated = Book.objects.filter(
                    pk=self.book.pk, isavailable=True
                ).update(isavailable=False)

                if not updated:
                    raise forms.ValidationError("This book is already checked out.")

                checkout.save()
        return checkout


#============= Adham's custom feature ==================#
class ReturnForm(forms.Form):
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
            'placeholder': 'Enter ISBN of the book that was checked out',
        }),
    )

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

    def clean(self):
        cleaned_data = super().clean()

        # Only check once both fields individually passed validation
        if cleaned_data.get('student_id') and cleaned_data.get('book_isbn'):
            # The book must currently be checked out...
            if self.book.isavailable:
                raise forms.ValidationError("This book is not checked out.")

            # ...and by this student
            self.checkout = Checkout.objects.filter(
                student=self.student, book=self.book
            ).first()  # newest first (Meta ordering)

            if self.checkout is None:
                raise forms.ValidationError(
                    "This student doesn't have this book checked out."
                )
        return cleaned_data

    def save(self):
        with transaction.atomic():
            # Remove the checkout record and make the book available again
            deleted, _ = Checkout.objects.filter(pk=self.checkout.pk).delete()

            if not deleted:
                raise forms.ValidationError("This book has already been returned.")

            Book.objects.filter(pk=self.book.pk).update(isavailable=True)
        return self.checkout