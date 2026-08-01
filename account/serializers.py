from rest_framework import serializers
from django.contrib.auth.models import User

class SignUpSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'username', 'password', 'email')
        extra_kwargs = {
            'first_name' : {'required' : True, 'allow_blank' : False},
            'last_name' : {'required' : True, 'allow_blank' : False},
            'username' : {'required' : True, 'allow_blank' : False},
            'email' : {'required' : True, 'allow_blank' : False},
            'password': {'required' : True, 'write_only': True, 'min_length' : 8, 'allow_blank' : False}
        }

    def create(self, validated_data):
        user = User.objects.create_user(validated_data['username'], validated_data['email'], validated_data['password'])
        return user

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name')