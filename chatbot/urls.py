from django.urls import path

from . import views


urlpatterns = [
    path("", views.index, name="index"),
    path("python-practice/", views.python_practice, name="python_practice"),
    path("login/", views.login_view, name="login"),
    path("signup/", views.signup_view, name="signup"),
    path("logout/", views.logout_view, name="logout"),
    path("chat/", views.chat_data, name="chat_data"),
    path("logs/", views.view_logs, name="view_logs"),
]
