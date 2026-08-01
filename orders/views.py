from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view,permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated ,IsAdminUser
from rest_framework import status

from blogs.models import Book   
from .serializers import OrderSerializer
from .models import Order,OrderItem

# Create your views here.

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_orders(request):
    orders = Order.objects.all()
    serializer = OrderSerializer(orders, many=True)
    return Response({'orders' : serializer.data})

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def new_order(request):
    user = request.user
    data = request.data

    # 1. Extraction et validation initiale des articles
    order_items = data.get('order_Items', [])

    if not order_items or len(order_items) == 0:
        return Response(
            {'error': 'No order items provided'}, 
            status=status.HTTP_400_BAD_REQUEST
        )

    # 2. Validation des champs d'adresse obligatoires
    required_address_fields = ['city', 'zip_code', 'street', 'phone_no', 'country']
    for field in required_address_fields:
        if not data.get(field):
            return Response(
                {'error': f'Missing address field: {field}'}, 
                status=status.HTTP_400_BAD_REQUEST
            )

    # 3. Transaction atomique : Tout passe ou tout s'annule (Rollback)
    try:
        with transaction.atomic():
            total_amount = 0
            items_to_create = []

            # Phase A : Vérification des produits et calcul du montant sécurisé
            for item in order_items:
                book_id = item.get('book')
                quantity = item.get('quantity', 0)

                if not book_id or quantity <= 0:
                    return Response(
                        {'error': 'Invalid book ID or quantity'}, 
                        status=status.HTTP_400_BAD_REQUEST
                    )

                # Récupération du produit réel depuis la DB
                book = get_object_or_404(Book, id=book_id)

                # Vérification du stock disponible
                if book.stock < quantity:
                    return Response(
                        {'error': f'Not enough stock for product: {book.title}'}, 
                        status=status.HTTP_400_BAD_REQUEST
                    )

                # Calcul du prix basé sur la DB (Sécurité anti-triche)
                item_total = book.price * quantity
                total_amount += item_total

                items_to_create.append({
                    'book': book,
                    'quantity': quantity,
                    'price': book.price
                })

            # Phase B : Création de la commande principale
            order = Order.objects.create(
                user=user,
                city=data.get('city'),
                zip_code=data.get('zip_code'),
                street=data.get('street'),
                phone_no=data.get('phone_no'),
                country=data.get('country'),
                total_amount=total_amount,
            )

            # Phase C : Création des OrderItems et décrémentation des stocks
            for item in items_to_create:
                book = item['book']
                qty = item['quantity']

                OrderItem.objects.create(
                    book=book,
                    order=order,
                    name=book.title,
                    quantity=qty,
                    price=item['price']
                )

                # Mise à jour du stock
                book.stock -= qty
                book.save()

            serializer = OrderSerializer(order, many=False)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

    except Exception as e:
        return Response(
            {'error': f'An error occurred while creating order: {str(e)}'}, 
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_order(request,bk):
    order =get_object_or_404(Order, id=bk)

    serializer = OrderSerializer(order,many=False)
    return Response({'order':serializer.data})


@api_view(['PUT'])
@permission_classes([IsAuthenticated,IsAdminUser])
def process_order(request,bk):
    order =get_object_or_404(Order, id=bk)
    order.status = request.data.get('status')
    order.save()
     
    serializer = OrderSerializer(order,many=False)
    return Response({'order':serializer.data})


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_order(request,bk):
    order =get_object_or_404(Order, id=bk) 
    order.delete()
      
    return Response({'details': "order is deleted"})
