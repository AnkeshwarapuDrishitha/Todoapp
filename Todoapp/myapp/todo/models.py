from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Task(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    task_name=models.CharField(max_length=255)
    task_date=models.DateField()
    task_time=models.TimeField()
    status_choice=[("pending","pending"),("completed","completed")]
    status=models.CharField(max_length=10,choices=status_choice)
    created_at=models.DateTimeField(auto_now_add=True)
def str__(self):
    return f"({self.task},{self.status})"

