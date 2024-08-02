# from django.db import models
# from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
# # from .manager import CustomUserManager
# from django.utils.text import slugify


# # class CustomUser(AbstractBaseUser, PermissionsMixin):
# #     name = models.CharField(max_length=30)
# #     email = models.EmailField(unique=True)
# #     phone_number = models.CharField(max_length=10, blank=True, null=True)
# #     is_active = models.BooleanField(default=True)
# #     is_staff = models.BooleanField(default=False)

# #     objects = CustomUserManager()

# #     USERNAME_FIELD = "email"
# #     REQUIRED_FIELDS = ["name"]

# #     def __str__(self):
# #         return self.email


# class Courses_Category(models.Model):
#     name = models.CharField(max_length=255, unique=True)
#     description = models.TextField(blank=True)
#     parent_category = models.ForeignKey(
#         "self",
#         null=True,
#         blank=True,
#         on_delete=models.CASCADE,
#         related_name="subcategories",
#     )

#     def __str__(self):
#         return self.name


# class Course(models.Model):
#     STATUS_CHOICES = [
#         ("draft", "Draft"),
#         ("published", "Published"),
#     ]

#     title = models.CharField(max_length=255)
#     description = models.TextField(blank=True)
#     category = models.ForeignKey(
#         Courses_Category,
#         null=True,
#         blank=True,
#         on_delete=models.SET_NULL,
#         related_name="courses",
#     )
#     instructor = models.CharField(max_length=255, blank=True)
#     duration = models.PositiveIntegerField(blank=True, null=True)

#     published_date = models.DateField(null=True, blank=True)
#     image = models.ImageField(upload_to="course_images/", null=True, blank=True)
#     prerequisites = models.TextField(blank=True)
#     enrollment_fee = models.DecimalField(
#         max_digits=10, decimal_places=2, null=True, blank=True
#     )
#     slug = models.SlugField(unique=True, blank=True)
#     status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="draft")

#     def save(self, *args, **kwargs):
#         # Generate a slug automatically when saving the course
#         if not self.slug:
#             self.slug = slugify(self.title)
#         super().save(*args, **kwargs)

#     def __str__(self):
#         return self.title


# class DailyQuizTopic(models.Model):
#     topic_name = models.CharField(max_length=255, unique=True)

#     def __str__(self):
#         return self.topic_name


# class DailyQuizQuestion(models.Model):
#     topic = models.ForeignKey(DailyQuizTopic, on_delete=models.CASCADE)
#     question_text = models.TextField()
#     explanation = models.TextField()
#     option_1 = models.CharField(max_length=255, default=None, null=True)
#     option_2 = models.CharField(max_length=255, default=None, null=True)
#     option_3 = models.CharField(max_length=255, default=None, null=True)
#     option_4 = models.CharField(max_length=255, default=None, null=True)
#     OPTION_CHOICES = [
#         (1, "Option 1"),
#         (2, "Option 2"),
#         (3, "Option 3"),
#         (4, "Option 4"),
#     ]

#     # Define correct_option field using the predefined choices
#     correct_option = models.IntegerField(choices=OPTION_CHOICES, default=1)

#     def __str__(self):

#         return self.question_text


# class CurrentAffairs(models.Model):

#     STATUS_CHOICES = [
#         ("draft", "Draft"),
#         ("published", "Published"),
#     ]

#     date = models.DateField()
#     content = models.TextField(null=True, blank=True)
#     status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="draft")

#     def __str__(self):

#         return str(self.date)
