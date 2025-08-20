from django.db import models

# Create your models here.

from django.contrib.auth import get_user_model

User = get_user_model()

class Todo(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="todos")
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    is_read = models.BooleanField(default=False)  # "Mark as read" flag
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title
