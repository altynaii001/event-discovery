from django.contrib import admin
from .models import Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "date", "location", "category", "created_at")
    search_fields = ("title", "location", "category")
    list_filter = ("date", "category")
