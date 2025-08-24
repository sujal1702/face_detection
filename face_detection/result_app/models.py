from django.db import models

# Create your models here.
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='images/')
    maths = models.IntegerField()
    science = models.IntegerField()
    attendance = models.IntegerField()
    result = models.CharField(max_length=10)  # Pass or Fail

    def __str__(self):
        return self.name
