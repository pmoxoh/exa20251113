from django.db import models
# Create your models here.

class Salt(models.Model):
    pre = models.CharField()
    post = models.CharField()

