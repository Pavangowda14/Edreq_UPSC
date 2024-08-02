from django.db import models
from django.utils.text import slugify

class Courses_Category(models.Model):
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True)
    parent_category = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name="subcategories",
    )

    def __str__(self):
        return self.name


class Course(models.Model):
    STATUS_CHOICES = [
        ("draft", "Draft"),
        ("published", "Published"),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    category = models.ForeignKey(
        Courses_Category,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="courses",
    )
    instructor = models.CharField(max_length=255, blank=True)
    duration = models.PositiveIntegerField(blank=True, null=True)

    published_date = models.DateField(null=True, blank=True)
    image = models.ImageField(upload_to="course_images/", null=True, blank=True)
    prerequisites = models.TextField(blank=True)
    enrollment_fee = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True
    )
    slug = models.SlugField(unique=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="draft")

    def save(self, *args, **kwargs):
        # Generate a slug automatically when saving the course
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

