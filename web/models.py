# app_name/models.py
from django.db import models

class Person(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    age = models.IntegerField()
    dob = models.DateField()  # Date of Birth
    id_number = models.CharField(max_length=50)
    mobile_number = models.CharField(max_length=15)

    def __str__(self):
        return self.name
