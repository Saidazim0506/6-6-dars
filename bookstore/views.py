from django.shortcuts import render, get_object_or_404
from .models import Book, Genre

def index(request, genre_id=None):
    genres = Genre.objects.all()
    books = Book.objects.all()
    active_genre = None

    if genre_id:
        active_genre = get_object_or_404(Genre, id=genre_id)
        books = books.filter(genre=active_genre)

    return render(request, "bookstore/index.html", {
        "genres": genres,
        "books": books,
        "active_genre": active_genre
    })


def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, "bookstore/book_detail.html", {"book": book})
