from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Book(models.Model):
    title = models.CharField(max_length=150)
    author = models.CharField(max_length=100)
    pages = models.IntegerField()
    genre = models.CharField(max_length=50)
    is_best_seller = models.BooleanField(default=False)
    is_read = models.BooleanField(default=False)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)



class Review(models.Model):
    class Ratings(models.TextChoices):
        BAD = "Bad", "Bad"
        GOOD = "Good", "Good"

    rating = models.CharField(max_length=10, choices=Ratings.choices)
    comment = models.TextField()
    book = models.ForeignKey(Book, on_delete=models.CASCADE)