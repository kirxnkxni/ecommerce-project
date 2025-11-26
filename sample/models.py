from django.db import models

# Create your models here.
class student(models.Model):
    stud_id=models.IntegerField()
    name=models.CharField(max_length=10)
    age=models.IntegerField()

def __str__(self):
    return self.stud_id