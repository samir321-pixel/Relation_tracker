"""This module defines the LogoutView for blacklisting a user's refresh token upon logout."""
from typing import TYPE_CHECKING

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.token_blacklist.models import (
    BlacklistedToken,
    OutstandingToken,
)

if TYPE_CHECKING:
    from rest_framework.request import Request


class LogoutView(APIView):
    """API endpoint to log out an authenticated user by blacklisting their refresh token."""

    permission_classes = [
        IsAuthenticated,
    ]

    def post(self, request: "Request") -> Response:
        """
        Blacklists the refresh token provided in the request body.

        Args:
            request (Request): The HTTP request object containing the refresh token.

        Returns:
            Response: A DRF Response indicating success or failure of logout.
        """
        try:
            refresh = self.request.data["refresh"]
            query = OutstandingToken.objects.filter(user=self.request.user)
            for i in query:
                if i.token == refresh:
                    BlacklistedToken.objects.get_or_create(token=i)
            return Response(
                {"Logout successfully"}, status=status.HTTP_205_RESET_CONTENT
            )
        except TokenError:
            return Response(
                {"error": "Invalid token"}, status=status.HTTP_400_BAD_REQUEST
            )
        except Exception:
            return Response(
                {"error": "Something went wrong"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
