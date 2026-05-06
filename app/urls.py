from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import AUTHVS, OneMVS, TwoMVS


router = DefaultRouter()
router.register(r'auth', AUTHVS, basename='auth')
router.register(r'ones', OneMVS, basename='ones')
router.register(r'twos', TwoMVS, basename='twos')


urlpatterns = [
    path('', include(router.urls))
]