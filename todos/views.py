# todos/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from django.urls import reverse_lazy
from .models import Task
from .forms import TaskForm
from django.http import HttpResponseRedirect
from django.views.decorators.http import require_POST

# --- Function-Based View for Toggle (Simpler for a single action) ---


@require_POST
def task_toggle_complete(request, pk):
    """
    Toggles the 'completed' status of a task.
    Uses POST to avoid security issues with state-changing GET requests.
    """
    task = get_object_or_404(Task, pk=pk)
    # Toggle the boolean field
    task.completed = not task.completed
    task.save()
    # Redirect back to the task list view
    return HttpResponseRedirect(reverse_lazy("todos:list"))


# --- Class-Based Views for CRUD ---


class TaskListView(ListView):
    """
    Displays a list of all tasks.
    Maps to the 'list' URL.
    """

    model = Task
    template_name = "todos/task_list.html"
    context_object_name = "tasks"


class TaskDetailView(DetailView):
    """
    Displays the details of a single task.
    Maps to the 'detail' URL.
    """

    model = Task
    template_name = "todos/task_detail.html"
    context_object_name = "task"


class TaskCreateView(CreateView):
    """
    Handles the creation of a new task.
    Maps to the 'create' URL.
    """

    model = Task
    form_class = TaskForm
    template_name = "todos/task_form.html"
    # Redirect to the task list on success
    success_url = reverse_lazy("todos:list")


class TaskUpdateView(UpdateView):
    """
    Handles the updating of an existing task.
    Maps to the 'update' URL.
    """

    model = Task
    form_class = TaskForm
    template_name = "todos/task_form.html"

    # Redirect to the task detail page on success
    def get_success_url(self):
        """Override to redirect to the detail view of the updated task."""
        return reverse_lazy("todos:detail", kwargs={"pk": self.object.pk})


class TaskDeleteView(DeleteView):
    """
    Handles the deletion of a task.
    Maps to the 'delete' URL.
    """

    model = Task
    template_name = "todos/task_confirm_delete.html"
    context_object_name = "task"
    # Redirect to the task list on success
    success_url = reverse_lazy("todos:list")
