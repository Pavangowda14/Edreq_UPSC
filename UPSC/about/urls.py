from django.urls import path
from . import views

urlpatterns = [
    path("prelims_gs1", views.prelims_gs1, name="prelims_gs1"),
    path("prelims_gs2", views.prelims_gs2, name="prelims_gs2"),
]