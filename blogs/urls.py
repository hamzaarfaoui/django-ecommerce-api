from django.urls import path

from . import views

urlpatterns = [
    path('', views.books, name='books'),
    path('<int:book_id>/', views.book, name='book'),
    #path('booksapi/', views.BooksView.as_view(), name='booksapi'),
    #path('books/api/', views.get_all_books, name='booksapi'),
]