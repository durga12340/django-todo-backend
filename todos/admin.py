from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Todo

@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "owner", "is_read", "created_at")
    list_filter = ("is_read", "created_at")
    search_fields = ("title", "description", "owner__username")
