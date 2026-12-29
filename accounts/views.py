from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from .serializers import RegisterSerializer, LoginSerializer
from .models import Profile
from adminpanel.utils import fire_trigger

class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Registration successful"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# class LoginView(APIView):
#     def post(self, request):
#         serializer = LoginSerializer(data=request.data)
#         if serializer.is_valid():
#             email = serializer.validated_data['email']
#             password = serializer.validated_data['password']

#             user = authenticate(username=email, password=password)
#             if user is not None:
#                 token, created = Token.objects.get_or_create(user=user)
#                 profile = Profile.objects.get(user=user)
#                 return Response({
#                     "token": token.key,
#                     "name": user.first_name,
#                     "email": user.email,
#                     "phone": profile.phone,
#                     "is_admin": profile.is_admin
#                 }, status=status.HTTP_200_OK)
#             return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            email = serializer.validated_data['email']
            password = serializer.validated_data['password']

            user = authenticate(username=email, password=password)
            if user is not None:
                token, created = Token.objects.get_or_create(user=user)
                profile = Profile.objects.get(user=user)

                # NAYA CODE — yahan trigger fire hoga
                # fire_trigger('Login', profile.phone, user.first_name)
                fire_trigger('Login', profile.phone, user.email, user.first_name)

                return Response({
                    "token": token.key,
                    "name": user.first_name,
                    "email": user.email,
                    "phone": profile.phone,
                    "is_admin": profile.is_admin
                }, status=status.HTTP_200_OK)
            return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LogoutView(APIView):
    def post(self, request):
        phone = request.data.get('phone')
        email = request.data.get('email')
        name = request.data.get('name')

        if phone and email:
            fire_trigger('Logout', phone, email, name or "User")

        return Response({"message": "Logged out successfully"}, status=status.HTTP_200_OK)