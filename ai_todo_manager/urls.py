# ai_todo_manager/urls.py

"""
URL configuration for ai_todo_manager project.
"""
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path("admin/", admin.site.urls),
    # Include the todos app URLs
    path("todos/", include("todos.urls")),
    # Redirect the base URL to the todos list
    path("", lambda request: redirect("todos:list", permanent=True)),
]
