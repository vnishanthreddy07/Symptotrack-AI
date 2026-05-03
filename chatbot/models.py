from django.db import models


class ChatLog(models.Model):
    SIGNUP = "signup"
    LOGIN = "login"
    LOGOUT = "logout"
    CHAT = "chat"
    EVENT_CHOICES = [
        (SIGNUP, "Signup"),
        (LOGIN, "Login"),
        (LOGOUT, "Logout"),
        (CHAT, "Chat"),
    ]

    username = models.CharField(max_length=150, default="guest")
    event_type = models.CharField(max_length=20, choices=EVENT_CHOICES, default=CHAT)
    question = models.TextField(blank=True, default="")
    advice = models.TextField(blank=True, default="")
    chatbot_reply = models.TextField(blank=True, default="")
    success = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.username}: {self.event_type}"
