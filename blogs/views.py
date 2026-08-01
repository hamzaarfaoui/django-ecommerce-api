from django.shortcuts import render, get_object_or_404
from django.db.models import Q  # Import indispensable pour les requêtes ORM avec des filtres OR (|)
from django.core.paginator import Paginator
from .models import Book
from .forms import SearchForm
from django.http import JsonResponse
from django.views import View
from rest_framework import serializers


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'price'] #'__all__'
    def to_representation(self, instance):
        return {
            'id': instance.id,
            'title': instance.title,
            'price': instance.price,
        }


# Create your views here.


def book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    context = {'book': book}
    return render(request, "books/show.html", context)


def books(request):
    form = SearchForm(request.GET or None)
    
    # Requête de base
    queryset = Book.objects.filter()

    # Filtrage sécurisé via le formulaire
    if form.is_valid():
        keyword = form.cleaned_data.get('keyword')
        category = form.cleaned_data.get('category')
        price_min = form.cleaned_data.get('price_min')
        price_max = form.cleaned_data.get('price_max')

        # 1. Filtre Mot-clé (Titre OR Contenu)
        if keyword:
            queryset = queryset.filter(
                Q(title__icontains=keyword) | Q(content__icontains=keyword)
            )

        # 2. Filtre Catégorie
        if category:
            queryset = queryset.filter(category=category)

        # 3. Filtre Prix Min / Max
        if price_min is not None:
            queryset = queryset.filter(price__gte=price_min)
            
        if price_max is not None:
            queryset = queryset.filter(price__lte=price_max)

    paginator = Paginator(queryset, 2) # 3 livres par page
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    context = {
        'searchForm': form,
        #'books': queryset,
        'page_obj': page_obj,
        'books': page_obj.object_list,
    }

    # Si c'est une requête AJAX envoyée par jQuery
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return render(request, "books/partials/_book_list.html", context)

    return render(request, "books/index.html", context)

class BooksView(View):
    def get(self, request):
        books = Book.objects.all()
        #data = [book for book in books.values()]
        serializer = BookSerializer(books, many=True)
        return JsonResponse(serializer.data, safe=False)
        #return JsonResponse({'books' : data})
