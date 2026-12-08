from django.db import models


class abc1(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    city = models.CharField(max_length=100, default="bhopal", null=False)
    mobno = models.IntegerField(unique=True)
    contact = models.IntegerField(unique=True, default=6757)  

