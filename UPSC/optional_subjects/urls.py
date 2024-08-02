from django.urls import path
from . import views


urlpatterns = [
    path("optional", views.optional, name="optional"),
]