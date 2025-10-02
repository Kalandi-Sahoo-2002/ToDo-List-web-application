from django.contrib import admin
from home.models import TaskModel

# Register your models here. so that admin can know about your model
admin.site.register(TaskModel) #TaskModel now registered
