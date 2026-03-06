from django.db import models

# Create your models here.

class Todo(models.Model):
    task_name = models.CharField(max_length=200)
    task_description = models.CharField(max_length=100)
    task_assigned = models.CharField(max_length=100)

    def __str__(self):
        return self.task_name
