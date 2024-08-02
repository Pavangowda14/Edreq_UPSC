from django.contrib import admin
from .models import DailyQuizTopic, DailyQuizQuestion

admin.site.register(DailyQuizTopic)
admin.site.register(DailyQuizQuestion)