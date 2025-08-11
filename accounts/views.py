# accounts/views.py

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm
from .models import CustomUser

# JWT imports
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import status
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.permissions import AllowAny

# Original Session-Based Views (unchanged)
def register(request):
    permission_classes =[AllowAny]
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'accounts/login.html', {'error': 'Invalid credentials'})
    return render(request, 'accounts/login.html')

@login_required
def user_logout(request):
    logout(request)
    return redirect('login')

@login_required
def admin_view(request):
    if request.user.role != CustomUser.ADMIN:
        return render(request, 'accounts/access_denied.html')
    return render(request, 'accounts/admin.html')

@login_required
def editor_view(request):
    if request.user.role not in [CustomUser.ADMIN, CustomUser.EDITOR]:
        return render(request, 'accounts/access_denied.html')
    return render(request, 'accounts/editor.html')

@login_required
def viewer_view(request):
    return render(request, 'accounts/viewer.html')

@login_required
def user_list(request):
    if request.user.role != CustomUser.ADMIN:
        return render(request, 'accounts/access_denied.html')
    users = CustomUser.objects.all()
    return render(request, 'accounts/user_list.html', {'users': users})

# New JWT Views
@api_view(['POST'])
def jwt_login(request):
    username = request.data.get('username')
    password = request.data.get('password')
    
    user = authenticate(username=username, password=password)
    
    if user:
        refresh = RefreshToken.for_user(user)
        return Response({
            'access': str(refresh.access_token),
            'refresh': str(refresh),
            'role': user.role,
            'username': user.username
        })
    return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)

@api_view(['POST'])
def jwt_register(request):
    form = CustomUserCreationForm(request.data)
    if form.is_valid():
        user = form.save()
        refresh = RefreshToken.for_user(user)
        return Response({
            'access': str(refresh.access_token),
            'refresh': str(refresh),
            'role': user.role,
            'username': user.username
        }, status=status.HTTP_201_CREATED)
    return Response(form.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def jwt_logout(request):
    try:
        refresh_token = request.data.get('refresh')
        token = RefreshToken(refresh_token)
        token.blacklist()
        return Response({'message': 'Successfully logged out'}, status=status.HTTP_205_RESET_CONTENT)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def jwt_admin_view(request):
    if request.user.role != CustomUser.ADMIN:
        return Response({'error': 'Admin access required'}, status=status.HTTP_403_FORBIDDEN)
    return Response({'message': 'Welcome Admin!'})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def jwt_editor_view(request):
    if request.user.role not in [CustomUser.ADMIN, CustomUser.EDITOR]:
        return Response({'error': 'Editor access required'}, status=status.HTTP_403_FORBIDDEN)
    return Response({'message': 'Welcome Editor!'})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def jwt_viewer_view(request):
    return Response({'message': 'Welcome Viewer!'})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def jwt_user_list(request):
    if request.user.role != CustomUser.ADMIN:
        return Response({'error': 'Admin access required'}, status=status.HTTP_403_FORBIDDEN)
    users = CustomUser.objects.values('id', 'username', 'email', 'role')
    return Response(list(users))