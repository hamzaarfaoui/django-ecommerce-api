from rest_framework import serializers
from blogs.models import Book
from blogs.models import Review
from .models import Product

class BookSerializer(serializers.ModelSerializer):
    reviews = serializers.SerializerMethodField(method_name='get_reviews',read_only=True)
    class Meta:
        model = Book
        fields = '__all__'

    def get_reviews(self,obj):
        reviews = obj.reviews.all()
        serializer = ReviewSerializer(reviews,many=True)
        return serializer.data

class ReviewSerializer(serializers.ModelSerializer):

    class Meta:
        model = Review
        fields = "__all__"