from django.urls import path
from . import views


urlpatterns = [
        path(
        "current-affairs",
        views.daily_current_affairs,
        name="daily-current-affairs",
    ),
    path(
        "current_affair/<str:date>/",
        views.daily_current_affairs_content,
        name="daily_current_affairs_content",
    ),
]