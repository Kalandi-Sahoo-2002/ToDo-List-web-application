from django.db import models

# Create your models here. Model is nothing but a python class, it is a table in DB
class TaskModel(models.Model):
    taskTitle = models.CharField(max_length = 30)
    taskDesc = models.TextField()
    time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.taskTitle + " - " + self.taskDesc