from django.urls import path
from . import views


urlpatterns = [
    path("quiz", views.daily_quiz_question, name="quiz"),
]