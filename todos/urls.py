# todos/urls.py

from django.urls import path
from . import views

# Set an app_name for namespacing URLs (e.g., {% url 'todos:list' %})
app_name = "todos"

urlpatterns = [
    # READ: List all tasks
    path("", views.TaskListView.as_view(), name="list"),
    # CREATE: Create a new task
    path("new/", views.TaskCreateView.as_view(), name="create"),
    # READ: Detail view of a single task
    path("<int:pk>/", views.TaskDetailView.as_view(), name="detail"),
    # UPDATE: Edit an existing task
    path("<int:pk>/edit/", views.TaskUpdateView.as_view(), name="update"),
    # DELETE: Delete a task
    path("<int:pk>/delete/", views.TaskDeleteView.as_view(), name="delete"),
    # TOGGLE: Mark task as completed/uncompleted
    path("<int:pk>/toggle/", views.task_toggle_complete, name="toggle_complete"),
]
