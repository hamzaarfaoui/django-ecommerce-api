from django.shortcuts import get_object_or_404
from .models import Product
from blogs.models import Book, Review
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from .serializers import BookSerializer
from .filters import BooksFilter
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from django.db.models import Avg

# Create your views here.

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_all_books(request):
    filterset = BooksFilter(request.GET, queryset=Book.objects.all().order_by('-price'))
    count = filterset.qs.count()
    resPage = 2
    paginator = PageNumberPagination()
    paginator.page_size = resPage
    queryset = paginator.paginate_queryset(filterset.qs, request)
    serializer = BookSerializer(queryset, many=True)
    return Response({"books" : serializer.data, "per page" : resPage, "total" : count})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    serializer = BookSerializer(book)
    return Response({"data" : serializer.data})

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def new_book(request):
    data = request.data
    serializer = BookSerializer(data=data)
    if serializer.is_valid():
        #book = Book.objects.create(**data, user = request.user)
        book = serializer.save(user=request.user)
        res = BookSerializer(book, many=False)
    else:
        return Response({"error" : serializer.errors})
    return Response({"book" : res.data})

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    # Vérification du propriétaire du livre
    if book.user != request.user:
        return Response(
            {"error": "Sorry, you cannot update this book"}, 
            status=status.HTTP_403_FORBIDDEN
        )
    
    # Utilisation du Serializer pour effectuer la mise à jour proprement
    serializer = BookSerializer(instance=book, data=request.data, partial=True)
    
    if serializer.is_valid():
        serializer.save()
        return Response({"book": serializer.data}, status=status.HTTP_200_OK)
    
    return Response({"error": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_book(request,book_id):
    book = get_object_or_404(Book,id=book_id)

    if book.user != request.user:
        return Response({"error":"Sorry you can not update this book"}
                        , status=status.HTTP_403_FORBIDDEN)
     

    book.delete() 
    return Response({"details":"Delete action is done"},status=status.HTTP_200_OK)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_review(request, book_id):
    user = request.user
    book = get_object_or_404(Book, id=book_id)
    data = request.data

    # 1. Extraction sécurisée des données de la requête
    rating_val = data.get('rating')
    comment_val = data.get('comment', '')

    # 2. Validation de la présence du rating et de sa plage (1 à 5)
    if rating_val is None or not (1 <= float(rating_val) <= 5):
        return Response(
            {"error": "Please select a rating between 1 and 5."},
            status=status.HTTP_400_BAD_REQUEST
        )

    # 3. Vérification si l'utilisateur a déjà laissé un avis
    review = book.reviews.filter(user=user)

    if review.exists():
        # Mise à jour de l'avis existant
        review.update(rating=rating_val, comment=comment_val)
        message = "Book review updated"
    else:
        # Création d'un nouvel avis
        Review.objects.create(
            user=user,
            book=book, 
            rating=rating_val,
            comment=comment_val
        )
        message = "Book review created"

    # 4. Recalcul automatique de la moyenne des notes du livre (DRY)
    avg_rating = book.reviews.aggregate(avg_ratings=Avg('rating'))['avg_ratings']
    book.ratings = avg_rating or 0
    book.save()

    return Response({'details': message}, status=status.HTTP_200_OK)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_review(request, book_id):
    user = request.user
    book = get_object_or_404(Book, id=book_id)
    
    # On cherche l'avis rédigé par l'utilisateur pour ce produit
    review = book.reviews.filter(user=user)
    
    if not review.exists():
        return Response(
            {'error': 'Review not found'}, 
            status=status.HTTP_404_NOT_FOUND
        )
    
    # 1. Suppression de l'avis
    review.delete()
    
    # 2. Recalcul de la moyenne des avis restants
    rating = book.reviews.aggregate(avg_ratings=Avg('rating'))
    avg_rating = rating['avg_ratings'] or 0
    
    # 3. Mise à jour et sauvegarde du produit (s'exécute TOUJOURS)
    book.ratings = avg_rating
    book.save()
    
    return Response(
        {'details': 'Book review deleted'}, 
        status=status.HTTP_200_OK
    )
