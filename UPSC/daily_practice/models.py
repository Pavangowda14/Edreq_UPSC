from django.db import models

class DailyQuizTopic(models.Model):
    topic_name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.topic_name


class DailyQuizQuestion(models.Model):
    topic = models.ForeignKey(DailyQuizTopic, on_delete=models.CASCADE)
    question_text = models.TextField()
    explanation = models.TextField()
    option_1 = models.CharField(max_length=255, default=None, null=True)
    option_2 = models.CharField(max_length=255, default=None, null=True)
    option_3 = models.CharField(max_length=255, default=None, null=True)
    option_4 = models.CharField(max_length=255, default=None, null=True)
    OPTION_CHOICES = [
        (1, "Option 1"),
        (2, "Option 2"),
        (3, "Option 3"),
        (4, "Option 4"),
    ]

    # Define correct_option field using the predefined choices
    correct_option = models.IntegerField(choices=OPTION_CHOICES, default=1)

    def __str__(self):

        return self.question_text

