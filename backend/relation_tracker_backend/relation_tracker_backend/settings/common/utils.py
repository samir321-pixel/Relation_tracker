"""This module provides utility functions for settings."""
import typing


def get_installed_apps(debug: bool) -> typing.List:
    """Define apps for project."""
    default_apps = [
        "django.contrib.admin",
        "django.contrib.auth",
        "django.contrib.contenttypes",
        "django.contrib.sessions",
        "django.contrib.messages",
        "django.contrib.staticfiles",
    ]

    relation_tracker_backend_apps = [
        "relation_tracker_app",
    ]

    third_party_packages = [
        "rest_framework",
        "rest_framework_simplejwt",
        "drf_yasg",
    ]

    installed_apps = default_apps + relation_tracker_backend_apps + third_party_packages

    if debug:
        dev_dependencies = ["corsheaders"]
        installed_apps = installed_apps + dev_dependencies

    return installed_apps


def get_middleware(debug: bool) -> typing.List:
    """Provide list of middleware for the application."""
    middleware = [
        "django.middleware.security.SecurityMiddleware",
        "corsheaders.middleware.CorsMiddleware",
        "django.contrib.sessions.middleware.SessionMiddleware",
        "django.middleware.common.CommonMiddleware",
        "django.middleware.csrf.CsrfViewMiddleware",
        "django.contrib.auth.middleware.AuthenticationMiddleware",
        "django.contrib.messages.middleware.MessageMiddleware",
        "django.middleware.clickjacking.XFrameOptionsMiddleware",
    ]
    return middleware


def get_email_backend(debug: bool) -> str:
    """Provide email backend config."""
    email_backend = "django.core.mail.backends.smtp.EmailBackend"
    return email_backend
