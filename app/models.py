from django.db import models

# Create your models here.

class Country(models.Model):
    coun_id=models.IntegerField(primary_key=True)
    coun_name=models.CharField(unique=True)
class Capital(models.Model):
    coun_id=models.OneToOneField(Country,on_delete=models.CASCADE)
    cap_id=models.IntegerField(primary_key=True)
    cap_name=models.CharField(unique=True)