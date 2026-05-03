from django.contrib import admin

from .models import ChatLog


@admin.register(ChatLog)
class ChatLogAdmin(admin.ModelAdmin):
    list_display = ("username", "question", "advice", "created_at")
    search_fields = ("username", "question", "advice")
