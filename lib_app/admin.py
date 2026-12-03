from django.contrib import admin
from .models import Book, Author, Publisher, Student, Checkout

# Register your models here.
admin.site.register(Book)
admin.site.register(Author)
admin.site.register(Publisher)
admin.site.register(Student)
admin.site.register(Checkout)

# Superuser password: tkh123-Supa
# Username: lib_project

