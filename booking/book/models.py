from django import forms
from django.db import models
class Counselor(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20)
    date = models.DateField()
    time = models.TimeField()
    specialisation = models.CharField(max_length=100,default='General')   

    def __str__(self):
        return self.name  
        
