# todos/forms.py

from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    """
    Form for creating and updating Task objects.
    """

    class Meta:
        """Meta options for TaskForm."""

        model = Task
        # Include all fields except auto-generated and auto-filled ones
        fields = ["title", "description", "completed"]
        widgets = {
            # Use a Textarea for the description for better user experience
            "description": forms.Textarea(attrs={"rows": 4}),
        }

    def clean_title(self):
        """Ensure the title is not just whitespace."""
        title = self.cleaned_data.get("title")
        if not title or not title.strip():
            raise forms.ValidationError("The title cannot be empty.")
        return title.strip()
