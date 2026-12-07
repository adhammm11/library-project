# database models for the project
# managed = True enables Django migrations.
from django.db import models


class Author(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    nationality = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'author'
        ordering = ['name']

    def __str__(self):
        return self.name


class Publisher(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        managed = True
        db_table = 'publisher'
        ordering = ['name']

    def __str__(self):
        return self.name


class Student(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)

    class Meta:
        managed = True
        db_table = 'student'
        ordering = ['name']

    def __str__(self):
        return self.name


class Book(models.Model):
    isbn = models.CharField(max_length=20, primary_key=True)
    title = models.CharField(max_length=100)
    publish_year = models.IntegerField(blank=True, null=True)
    category = models.CharField(max_length=100)
    isavailable = models.BooleanField(default=True)    
    author = models.ForeignKey(
        Author,
        on_delete=models.PROTECT,
        db_column='authorid',
        related_name='books',
        related_query_name='book'
    )
    publisher = models.ForeignKey(
        Publisher,
        on_delete=models.PROTECT,
        db_column='publisherid',
        related_name='books',
        related_query_name='book'
    )

    class Meta:
        managed = True
        db_table = 'book'
        ordering = ['title']

    def __str__(self):
        return f"{self.title} ({self.isbn})"


class Checkout(models.Model):
    id = models.AutoField(primary_key=True)
    checkout_date = models.DateField()
    book = models.ForeignKey(
        Book,
        on_delete=models.PROTECT,
        db_column='bookisbn',
        related_name='checkouts',
        related_query_name='checkout'
    )
    student = models.ForeignKey(
        Student,
        on_delete=models.PROTECT,
        db_column='studentid',
        related_name='checkouts',
        related_query_name='checkout'
    )

    class Meta:
        managed = True
        db_table = 'checkout'
        ordering = ['-checkout_date']

    def __str__(self):
        return f"{self.student} - {self.book.title} ({self.checkout_date})"

# =================== Marawan Feature C: Digital Waitlist model===============
class Waitlist(models.Model):
    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name='waitlist'
    )

    student_id = models.CharField(max_length=20)

    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'waitlist'
        ordering = ['joined_at']

    def __str__(self):
        return f"{self.student_id} - {self.book.title}"
#===================================================================