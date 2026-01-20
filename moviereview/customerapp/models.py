from django.db import models

# Create your models here.
class customertbl(models.Model):
    cname=models.CharField(max_length=255)
    cemail=models.EmailField()
    cusername=models.CharField(max_length=255)
    cpassword=models.CharField(max_length=255)


