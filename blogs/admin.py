from django.contrib import admin
from .models import Book

# Register your models here.

class BookAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'price', 'category', 'status']
    #list_display_links = ['title']
    list_editable = ['title', 'price', 'category', 'status']
    search_fields = ['title', 'price', 'category']
    list_filter = ['category', 'price', 'status']
    #fields = ['title', 'price']
    

admin.site.register(Book, BookAdmin)
