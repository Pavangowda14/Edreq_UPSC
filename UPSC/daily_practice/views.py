from django.shortcuts import render
from .models import DailyQuizQuestion
import json


def daily_quiz_question(request):
    questions = DailyQuizQuestion.objects.all()
    questions_json = json.dumps(list(questions.values()))
    return render(
        request,
        "daily_practice/daily_quiz.html",
        {"questions": questions, "questions_json": questions_json},
    )