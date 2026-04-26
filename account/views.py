from datetime import timedelta, timezone
from django.utils import timezone

from django.shortcuts import render

from rest_framework.generics import CreateAPIView

from rest_framework.views import APIView
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework import exceptions

from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

from account.authentication import JWTAuthentication, create_access_token, create_refresh_token, decode_refresh_token

from account.models import User, UserToken, TimeSlot

# Importing Serializers
from account.serializers import UserSerializer, PermissionSerializer, TimeSlotSerializer

# DRF Permissions
from rest_framework.permissions import IsAuthenticated
from rest_framework.permissions import AllowAny

# Creating Custom Permissions 
from .permissions import IsTeacherCanEdit, CanViewTimeSlot


@method_decorator(csrf_exempt, name='dispatch')
class RegisterAPIView(APIView):
    permission_classes = [AllowAny] #anyone can register
    
    def post(self, request):
        user = request.data
        print(f'User data received: {user}')
        
        if User.objects.filter(email=user['email']).exists():
            raise exceptions.APIException('Email already exists!')

        if User.objects.filter(username=user['username']).exists():
            raise exceptions.APIException('Username already exists!')

        if user['password'] != user['password_confirm']:
            raise exceptions.APIException('Passwords do not match!')

        serializer = UserSerializer(data=user)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
   
# User Login with JWT
class LoginAPIView(APIView):
    def post(self, request: Request):
        email = request.data['email']
        password = request.data['password']
        user = User.objects.filter(email=email).first()
        if user is None:
            raise exceptions.AuthenticationFailed('Invalid credentials')

        if not user.check_password(password):
            raise exceptions.AuthenticationFailed('Invalid credentials')
        
        access_token = create_access_token(user.id)
        refresh_token = create_refresh_token(user.id)

        # here we are storing the refresh token of a specific user with an expiration date of 7 days
        UserToken.objects.create(
            user=user, 
            token=refresh_token, 
            expired_at = timezone.now() + timedelta(days=7)
        )

        response = Response()
        response.set_cookie(key='refresh_token', value=refresh_token, httponly=True)
        response.data = {
            'access_token': access_token,
            'refresh_token': refresh_token
        }
        return response

# Check Authenticated User      
class UserAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]  # Ensure only authenticated users can access this view

    def get(self, request):
        user = request.user
        permissions = request.user.get_user_permissions()
        is_admin = request.auth.get('is_admin', False)
        serializer = UserSerializer(user)
        return Response({
            'user': serializer.data,
            'is_admin': is_admin,
            "permissions": list(permissions)
        })

# Generate new Access & Refresh token using the old Refresh token of the user
class RefreshAPIView(APIView):
    def post(self, request: Request):
        refresh_token = request.data.get('refresh_token') or request.COOKIES.get('refresh_token')

        if not refresh_token:
            return Response({'error': 'Refresh token not provided'}, status=400)

        try:
            user_id = decode_refresh_token(refresh_token)
            user = User.objects.get(pk=user_id)

            token_obj = UserToken.objects.filter(
                user=user,
                token=refresh_token,
                expired_at__gt=timezone.now()
            ).first()

            if not token_obj:
                return Response({'error': 'Invalid or expired refresh token'}, status=401)

        except User.DoesNotExist:
            return Response({'error': 'User not found'}, status=404)
        except Exception as e:
            return Response({'error': f'Invalid token: {str(e)}'}, status=401)

        # Invalidate the old token
        token_obj.delete()

        # Generate new tokens
        new_access_token = create_access_token(user.id)
        new_refresh_token = create_refresh_token(user.id)

        # Save new refresh token
        UserToken.objects.create(
            user=user,
            token=new_refresh_token,
            expired_at=timezone.now() + timedelta(days=7)
        )

        response = Response({
            'user': UserSerializer(user).data,
            'access_token': new_access_token,
            'refresh_token': new_refresh_token
        })
        response.set_cookie(key='refresh_token', value=new_refresh_token, httponly=True)
        return response

# User Logout
@method_decorator(csrf_exempt, name='dispatch')
class LogoutAPIView(APIView):

    def post(self, request: Request):
        refresh_token = request.data.get('refresh_token') or request.COOKIES.get('refresh_token')

        if not refresh_token:
            return Response({'detail': 'Refresh token missing'}, status=400)

        UserToken.objects.filter(token=refresh_token).delete()

        response: Response = Response({
            'status': 'success',
            'message': 'Logged out successfully'
        }, status=200)

        response.delete_cookie(key='refresh_token')
        return response


# --------------------- Logic for Custome Permissions ---------------------
# This view is meant for Teacher that will create a time slot
class TimeSlotCreateAPI(CreateAPIView):
    queryset = TimeSlot.objects.all()
    serializer_class = TimeSlotSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated, IsTeacherCanEdit]

    def post(self, request):
        serializer = TimeSlotSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(teacher=request.user)  # Set teacher as the logged-in user
            return Response(serializer.data, status=200)
        return Response(serializer.errors, status=400)

# This view is meant for Student that will return the list of all time slots
class TimeSlotListView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated, CanViewTimeSlot]

    def get(self, request):
        timeslots = TimeSlot.objects.all()
        serializer = TimeSlotSerializer(timeslots, many=True)
        return Response(serializer.data, status=200)
    
# This view will return the permissions of the user based on the user type (teacher or student)
class UserPermissionsView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        permissions = user.user_permissions.all()
        serializer = PermissionSerializer(permissions, many=True)
        return Response(serializer.data)