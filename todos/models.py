# todos/models.py

from django.db import models


class Task(models.Model):
    """
    Represents a single to-do task item.
    """

    title = models.CharField(max_length=200, help_text="The main task title.")
    description = models.TextField(
        blank=True, help_text="Detailed description of the task (optional)."
    )
    created_at = models.DateTimeField(
        auto_now_add=True, help_text="Timestamp of task creation."
    )
    completed = models.BooleanField(
        default=False, help_text="Whether the task has been completed."
    )

    class Meta:
        """Meta options for the Task model."""

        ordering = [
            "completed",
            "-created_at",
        ]  # Sort incomplete tasks first, then by newest
        verbose_name = "Task"
        verbose_name_plural = "Tasks"

    def __str__(self):
        """String representation of the Task."""
        return self.title

    def get_absolute_url(self):
        """Returns the URL to access a particular instance of the task."""
        from django.urls import reverse

        return reverse("todos:detail", args=[str(self.id)])
