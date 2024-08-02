# customusers/admin.py
# from django.contrib import admin
# # from django.contrib.auth.admin import UserAdmin
# from .models import (
#     # CustomUser,
#     Courses_Category,
#     Course,
#     DailyQuizTopic,
#     DailyQuizQuestion,
#     CurrentAffairs,
# )
# from .forms import CustomUserCreationForm, CustomUserChangeForm


# class CustomUserAdmin(UserAdmin):
#     add_form = CustomUserCreationForm
#     form = CustomUserChangeForm
#     model = CustomUser
#     list_display = [
#         "email",
#         "name",
#         "phone_number",
#         "is_active",
#         "is_staff",
#     ]

#     fieldsets = (
#         (None, {"fields": ("email", "password")}),
#         ("Personal info", {"fields": ("name", "phone_number")}),
#         ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser")}),
#         ("Important dates", {"fields": ("last_login", "date_joined")}),
#     )

#     add_fieldsets = (
#         (
#             None,
#             {
#                 "classes": ("wide",),
#                 "fields": ("email", "password1", "password2"),
#             },
#         ),
#     )

#     search_fields = ["email"]
#     ordering = ["email"]


# admin.site.register(CustomUser, CustomUserAdmin)
# admin.site.register(Courses_Category)
# admin.site.register(Course)
# admin.site.register(DailyQuizTopic)
# admin.site.register(DailyQuizQuestion)
# admin.site.register(CurrentAffairs)
