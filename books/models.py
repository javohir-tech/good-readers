from django.db import models
from django.contrib.auth.models import User


class Book(models.Model):
    title = models.CharField(max_length=64)
    description = models.CharField(max_length=64)
    isbn = models.CharField(max_length=6)


class Author(models.Model):
    first_name = models.CharField(max_length=64)
    last_name = models.CharField(max_length=64)
    email = models.CharField()
    bio = models.TextField()


class AuhtorBooks(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="auhtors")
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="books")


class BookReview(models.Model):

    class StartChoices(models.TextChoices):
        ZERO = "zero", "Zero"
        ONE = "one", "One"
        TWO = "two", "Two"
        Three = "three", "Three"
        FOUR = "four", "Four"
        FIVE = "five", "Five"

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="comments")
    comment = models.CharField(max_length=255)
    starts_given = models.CharField(
        max_length=5, choices=StartChoices.choices, default=StartChoices.ZERO
    )
