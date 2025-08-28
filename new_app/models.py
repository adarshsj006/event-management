from django import forms
from django.db import models
from django.forms import DateInput


# Create your models here.
class Events(models.Model):

    event = models.CharField(max_length=50)
    discription= models.CharField(max_length=300)
    date = models.DateField()
    location = models.CharField(max_length=300,default="kalpetta")

