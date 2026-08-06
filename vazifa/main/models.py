from django.db import models


class Brand(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Car(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    year = models.IntegerField()
    price = models.IntegerField()
    color = models.CharField(max_length=50)
    engine = models.CharField(max_length=50)
    description = models.TextField()

    def __str__(self):
        return self.name
