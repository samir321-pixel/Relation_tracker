"""This module defines the `RegisterSerializer` for handling user registration."""
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from rest_framework.validators import UniqueValidator


class RegisterSerializer(serializers.ModelSerializer):
    """
    Serializer for registering a new user.

    Fields:
        - username: Required, unique username.
        - email: Required, must be unique.
        - password: Required, validated using Django's built-in password validators.
        - password2: Required, used for password confirmation.
        - first_name: Required.
        - last_name: Required.
    """

    email = serializers.EmailField(
        required=True, validators=[UniqueValidator(queryset=User.objects.all())]
    )

    password = serializers.CharField(
        write_only=True, required=True, validators=[validate_password]
    )
    password2 = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = (
            "username",
            "password",
            "password2",
            "email",
            "first_name",
            "last_name",
        )
        extra_kwargs = {
            "first_name": {"required": True},
            "last_name": {"required": True},
        }

    def validate(self, attrs: dict) -> dict:
        """
        Validate that both password fields match.

        Args:
            attrs (dict): The input data for registration.

        Returns:
            dict: The validated data if passwords match.

        Raises:
            serializers.ValidationError: If passwords do not match.
        """
        if attrs["password"] != attrs["password2"]:
            raise serializers.ValidationError(
                {"password": "Password fields didn't match."}
            )

        return attrs

    def create(self, validated_data: dict) -> "User":
        """
        Create a new user instance with hashed password.

        Args:
            validated_data (dict): Validated input data.

        Returns:
            User: The newly created user instance.
        """
        user = User.objects.create(
            username=validated_data["username"],
            email=validated_data["email"],
            first_name=validated_data["first_name"],
            last_name=validated_data["last_name"],
        )

        user.set_password(validated_data["password"])
        user.save()
        return user
