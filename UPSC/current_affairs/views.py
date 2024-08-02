from django.shortcuts import render, redirect, get_object_or_404
from .models import CurrentAffairs

def daily_current_affairs(request):
    return render(request, "current_affairs/daily_current_affairs.html")


def daily_current_affairs_content(request, date):
    current_affair = get_object_or_404(CurrentAffairs, date=date)
    print(current_affair)
    context = {
        "current_affair": current_affair,
    }
    return render(request, "current_affairs/daily_current_affairs_content.html", context)
