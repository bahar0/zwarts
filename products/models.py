from django.db import models
from cloudinary.models import CloudinaryField
from . import managers


class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = CloudinaryField('image')
    artist = models.CharField(max_length=100)
    origin = models.CharField(max_length=50)
    origin_image = CloudinaryField('origin_image')
    origin_code = models.CharField(max_length=10)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    """
        I would use enums here 'cause strings make  code messy
        It's crucial issue IMHO
    """
    style = models.CharField(max_length=50, default="Unknown")
    category = models.CharField(max_length=20)
    status = models.CharField(max_length=10)
    
    objects = managers.ProductManager()

    def __str__(self):
        return self.name
