

# accounts/urls.py

from django.urls import path
from .views import (
    register, user_login, user_logout,
    admin_view, editor_view, viewer_view, user_list,
    jwt_login, jwt_register, jwt_logout,
    jwt_admin_view, jwt_editor_view, jwt_viewer_view, jwt_user_list
)

urlpatterns = [
    # Original Session-Based URLs
    path('register/', register, name='register'),
    path('login/', user_login, name='login'),
    path('logout/', user_logout, name='logout'),
    path('admin-page/', admin_view, name='admin'),
    path('editor-page/', editor_view, name='editor'),
    path('viewer-page/', viewer_view, name='viewer'),
    path('users/', user_list, name='user_list'),
    
    # New JWT URLs
    path('api/login/', jwt_login, name='jwt_login'),
    path('api/register/', jwt_register, name='jwt_register'),
    path('api/logout/', jwt_logout, name='jwt_logout'),
    path('api/admin/', jwt_admin_view, name='jwt_admin'),
    path('api/editor/', jwt_editor_view, name='jwt_editor'),
    path('api/viewer/', jwt_viewer_view, name='jwt_viewer'),
    path('api/users/', jwt_user_list, name='jwt_user_list'),
]