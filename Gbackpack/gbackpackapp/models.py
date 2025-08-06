from django.db import models

# Create your models here.
class UserData(models.Model):
    name=models.CharField(max_length=10)
    lastname=models.CharField(max_length=10)
    email=models.EmailField()
    message=models.TextField()

    def __str__(self):
        return self.name

class ImageData(models.Model):
    image=models.ImageField(upload_to="images/")
    name=models.CharField(max_length=50)
    price=models.IntegerField()

    def __str__(self):
        return self.name

class CartModel(models.Model):
    image=models.ImageField(upload_to="images/")
    name=models.CharField(max_length=50)
    price=models.IntegerField()
    quantity = models.IntegerField() 
    subtotal = models.IntegerField()

    def __str__(self):
        return self.name

class UserData1(models.Model):
    name=models.CharField(max_length=10)
    email=models.EmailField()
    password=models.IntegerField()

    def __str__(self):
        return self.name
