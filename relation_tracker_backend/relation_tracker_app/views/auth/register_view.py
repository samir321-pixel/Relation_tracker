"""This modules defines the RegisterView used to handle user registration."""
from relation_tracker_app.serializers import RegisterSerializer
from rest_framework import generics
from rest_framework.permissions import AllowAny


class RegisterView(generics.CreateAPIView):
    """
    API endpoint that allows new users to register.

    Inherits:
        rest_framework.generics.CreateAPIView

    Attributes:
        permission_classes (tuple): Allows unrestricted access.
        serializer_class (Serializer): Handles user registration logic.
    """

    permission_classes = (AllowAny,)
    serializer_class = RegisterSerializer
