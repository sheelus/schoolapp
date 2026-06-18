from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.
class CustomUser(AbstractUser):
    phone=models.IntegerField(null=True)
    gender=models.CharField(max_length=20,null=True)
    role=models.CharField(max_length=20,null=True)

class School(models.Model):
    school_name=models.CharField(max_length=20)
    location=models.CharField(max_length=20)
    principal=models.CharField(max_length=20)

class Student(models.Model):
    name=models.CharField(max_length=20)
    age=models.IntegerField()
    place=models.CharField(max_length=20)

    school=models.ForeignKey(School,on_delete=models.CASCADE,related_name="students") #relationship with already existing school table

    user=models.OneToOneField(CustomUser,on_delete=models.CASCADE) # relationship with already existing user table