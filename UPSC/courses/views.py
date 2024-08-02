from django.shortcuts import render
from .models import Courses_Category, Course

def courses(request):
    category_name = request.GET.get("category")
    subcategory_name = request.GET.get("subcategory")

    if subcategory_name:
        courses = Course.objects.filter(
            category__subcategories__name=subcategory_name, status="published"
        )
    elif category_name:
        courses = Course.objects.filter(
            category__name=category_name, status="published"
        )
    else:
        courses = Course.objects.filter(status="published")

    categories = Courses_Category.objects.all()

    context = {
        "categories": categories,
        "courses": courses,
        "selected_category": category_name,
        "selected_subcategory": subcategory_name,
    }

    return render(request, "courses/courses.html", context)


def course_view(request):
    return render(request, "courses/course-view.html")

