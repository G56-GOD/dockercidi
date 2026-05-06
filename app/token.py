from rest_framework import authentication


class MyToken(authentication.TokenAuthentication):
    keyword = 'Bearer'