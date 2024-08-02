from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib.auth import login, logout, authenticate
# # from .forms import CustomUserCreationForm, CustomAuthenticationForm
# from .models import Courses_Category, Course, DailyQuizQuestion, CurrentAffairs
# import json


def home(request):
    return render(request, "home.html")


# # def user_login(request):
# #     if request.method == "POST":
# #         form = CustomAuthenticationForm(request, request.POST)
# #         if form.is_valid():
# #             user = form.get_user()
# #             login(request, user)
# #             return redirect("/dashboard")
# #     else:
# #         form = CustomAuthenticationForm()

# #     return render(request, "login.html", {"form": form})


# # def user_logout(request):
# #     logout(request)
# #     return redirect("home")


# # def register(request):
#     if request.method == "POST":
#         form = CustomUserCreationForm(request.POST)

#         if form.is_valid():
#             form.save()

#             email = form.cleaned_data["email"]
#             password = form.cleaned_data["password1"]
#             user = authenticate(request, email=email, password=password)

#             if user is not None:
#                 login(request, user)
#                 return redirect("/dashboard")
#             else:
#                 return redirect("/login")

#         else:
#             errors = form.errors
#             return render(request, "register.html", {"form": form, "errors": errors})
#     else:
#         form = CustomUserCreationForm()

#     return render(request, "register.html", {"form": form})


# def courses(request):
#     category_name = request.GET.get("category")
#     subcategory_name = request.GET.get("subcategory")

#     if subcategory_name:
#         courses = Course.objects.filter(
#             category__subcategories__name=subcategory_name, status="published"
#         )
#     elif category_name:
#         courses = Course.objects.filter(
#             category__name=category_name, status="published"
#         )
#     else:
#         courses = Course.objects.filter(status="published")

#     categories = Courses_Category.objects.all()

#     context = {
#         "categories": categories,
#         "courses": courses,
#         "selected_category": category_name,
#         "selected_subcategory": subcategory_name,
#     }

#     return render(request, "courses.html", context)


def dashboard(request):
    return render(request, "dashboard.html")


# def course_view(request):
#     return render(request, "course-view.html")


# def prelims_gs1(request):
#     return render(request, "static_pages/prelims-gs1.html")


# def daily_quiz_question(request):
#     questions = DailyQuizQuestion.objects.all()
#     questions_json = json.dumps(list(questions.values()))
#     return render(
#         request,
#         "daily_quiz.html",
#         {"questions": questions, "questions_json": questions_json},
#     )


# def downloads(request):
#     return render(request, "downloads.html")


# def daily_current_affairs(request):

#     return render(request, "daily_current_affairs.html")


# def daily_current_affairs_content(request, date):
#     current_affair = get_object_or_404(CurrentAffairs, date=date)
#     print(current_affair)
#     context = {
#         "current_affair": current_affair,
#     }
#     return render(request, "daily_current_affairs_content.html", context)


# def download_view(request):
#     return render(request,"download_view.html")

# def optional(request):
#     return render(request,"optional.html")

# def dynamic_downloads(request):
#     return render(request,"dynamic-downloads.html")

def my_courses(request):
    return render(request,"my_courses.html")

def my_courses_view(request):
    return render(request,"my-course-view.html")

def my_courses_view_content(request):
    return render(request,"my_course_view_content.html")