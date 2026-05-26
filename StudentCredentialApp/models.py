from django.db import models


class AccessPoint(models.Model):
    sid = models.CharField(max_length=1000)
    company = models.CharField(max_length=1000)
    status = models.CharField(max_length=1000)