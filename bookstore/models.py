from django.db import models
from django.urls import reverse

# Create your models here.


class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255, blank=True)
    description = models.TextField(blank=True)
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    published_date = models.DateField(null=True, blank=True)
    price = models.IntegerField(null=True, blank=True)
    cover_image = models.ImageField(upload_to="book_covers/", null=True, blank=True)



    def __str__(self):
        return f"{self.title} — {self.author}" if self.author else self.title

    def get_absolute_url(self):
        return reverse("bookstore:book_detail", args=[str(self.id)])