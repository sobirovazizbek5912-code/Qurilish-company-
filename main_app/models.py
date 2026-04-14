from django.db import models


class Company(models.Model):
    name=models.CharField(max_length=200)
    owner=models.CharField(max_length=200)
    location=models.CharField(max_length=200)
    phone=models.CharField(max_length=200)

    def __str__(self):
        return self.name



class Building(models.Model):
    company=models.ForeignKey(Company,on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=255)
    floors = models.IntegerField()
    price = models.IntegerField()
    image = models.ImageField(upload_to='buildings/')

    def __str__(self):
        return self.name

