"""This module defines the authentication-related API endpoints."""

from django.urls import path
from relation_tracker_app.views import LogoutView, RegisterView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    # Obtain JWT access and refresh tokens
    path("login/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    # Refresh JWT access token using a refresh token
    path("login/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    # Register a new user
    path("register/", RegisterView.as_view(), name="auth_register"),
    # Logout and blacklist the refresh token
    path("logout/", LogoutView.as_view(), name="auth_logout"),
]
