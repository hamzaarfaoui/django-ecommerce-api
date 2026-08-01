from django.urls import path

from . import views

urlpatterns = [
    path('books/', views.get_all_books, name='books'),
    path('books/<int:book_id>/', views.get_book, name='book'),
    path('books/new', views.new_book, name='new_book'),
    path('books/update/<int:book_id>', views.update_book, name='update_book'),
    path('books/delete/<int:book_id>', views.delete_book, name='delete_book'),
    path('books/<str:book_id>/reviews', views.create_review,name='create_review'),
    path('<str:book_id>/reviews/delete', views.delete_review,name='delete_review')
]