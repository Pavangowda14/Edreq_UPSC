# from django.contrib.auth import views as auth_views
from django.urls import path
from . import views


urlpatterns = [
    path("", views.home, name="home"),
#     # path("login", views.user_login, name="login"),
#     # path("logout", views.user_logout, name="logout"),
#     # path("register", views.register, name="Register"),
    path("dashboard", views.dashboard, name="dashboard"),
    path("my-courses", views.my_courses, name="my-courses"),
    path("my-courses-view", views.my_courses_view, name="my-courses-view"),
    path("my-courses-view-content", views.my_courses_view_content, name="my_courses_view_content"),
#     path("courses", views.courses, name="courses"),
#     path("course", views.course_view, name="course"),
    # path("prelims-gs1", views.prelims_gs1, name="prelims-gs1"),
#     path("quiz", views.daily_quiz_question, name="quiz"),
#     path("downloads", views.downloads, name="downloads"),
#     path("downloads-download_view", views.download_view, name="download_view"),
#     path("dynamic-downloads", views.dynamic_downloads, name="dynamic_downloads"),
#     path("optional", views.optional, name="optional"),
#     path(
#         "current-affairs",
#         views.daily_current_affairs,
#         name="daily-current-affairs",
#     ),
#     path(
#         "current_affair/<str:date>/",
#         views.daily_current_affairs_content,
#         name="daily_current_affairs_content",
#     ),
]
