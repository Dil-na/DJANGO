from django.db import models

# Create your models here.
class student(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    course = models.CharField()
    def __str__(self):
        return f"student : {self.name}"