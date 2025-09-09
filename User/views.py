from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated
from .serializers import UserRegistrationSerializer
from .models import User
from django.contrib.auth import authenticate
# Create your views here.


#Generate Token Manaully

def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    
    return {
        'refresh' : str(refresh),
        'access' : str(refresh.access_token)
    }


#User Registration View
class RegistrationView(APIView):
    def post(self, request, format=None):
        serializer = UserRegistrationSerializer(data= request.data)
        if serializer.is_valid(raise_exception=True):
            user = serializer.save
            token = get_tokens_for_user(user)
            return Response({'token' : token, 'message' : 'User Registred Successfully'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)