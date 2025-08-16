from django.urls import path
from . import views

app_name = "bookstore"

urlpatterns = [
    path("", views.index, name="index"),
    path("genre/<int:genre_id>/", views.index, name="index_by_genre"),
    path("book/<int:pk>/", views.book_detail, name="book_detail"),
]
