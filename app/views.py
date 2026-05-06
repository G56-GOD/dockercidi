from django.shortcuts import render
from rest_framework.authtoken.models import Token
from rest_framework import response, permissions, status
from .models import User, One, Two
from .serializers import RegisterSer, LoginSer, OneSer, TwoSer
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.authentication import authenticate
# Create your views here.


class AUTHVS(viewsets.ViewSet):

    @action(methods=['post'], detail=False)
    def register(self, request):
        serializer = RegisterSer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return response.Response('Register suc', status=status.HTTP_201_CREATED)

    @action(methods=['post'], detail=False)
    def login(self, request):
        serializer = LoginSer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = authenticate(**serializer.validated_data)
        if not user:
            return response.Response('You invalid', status=status.HTTP_422_UNPROCESSABLE_ENTITY)
        token, _ = Token.objects.get_or_create(user=user)
        return response.Response({'data': {
                                'message': 'Login suc',
                                'token': token.key}}, status=status.HTTP_201_CREATED)


class OneMVS(viewsets.ModelViewSet):
    queryset = One.objects.all()
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = OneSer


class TwoMVS(viewsets.ModelViewSet):
    queryset = Two.objects.all()
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = TwoSer



