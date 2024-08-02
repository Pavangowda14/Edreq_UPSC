from django.urls import path
from . import views


urlpatterns = [
    path("downloads", views.downloads, name="downloads"),
    path("static_downloads", views.static_downloads, name="static_downloads"),
    path("dynamic_downloads", views.dynamic_downloads, name="dynamic_downloads"),
]