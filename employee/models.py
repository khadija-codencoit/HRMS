from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class EmployeeDetails(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    empcode = models.CharField(max_length=50,null=True)
    department = models.CharField(max_length=50,null=True)
    designation = models.CharField(max_length=50,null=True)
    contact = models.CharField(max_length=50,null=True)
    gender = models.CharField(max_length=50,null=True)
    joining_date = models.DateField(null=True)

    def __str__(self):
        return self.user.username
