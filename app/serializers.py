from rest_framework import serializers
from .models import User, One, Two


class RegisterSer(serializers.Serializer):
    username=serializers.CharField(required=True)
    password=serializers.CharField(required=True, write_only=True)
    confirm_password=serializers.CharField(required=True, write_only=True)

    def validate(self, attrs):
        username, password, confirm_password = attrs['username'], attrs['password'], attrs['confirm_password']
        if User.objects.filter(username=username).exists():
            raise serializers.ValidationError('Username already exists')
        if confirm_password != password:
            raise serializers.ValidationError('Passwords invalid')
        return attrs

    def create(self, validated_data):
        validated_data.pop('confirm_password')
        return User.objects.create_user(**validated_data)


class LoginSer(serializers.Serializer):
    username = serializers.CharField(required=True)
    password = serializers.CharField(required=True, write_only=True)


class OneSer(serializers.ModelSerializer):
    class Meta:
        model = One
        field = ['name',]
        read_only_fields = ['id',]


class TwoSer(serializers.ModelSerializer):
    model = One
    field = ['name', 'oneid']
    read_only_fields = ['id',]



