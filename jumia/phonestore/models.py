from django.db import models

# Create your models here.
class Phone(models.Model):
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    # image = models.ImageField(upload_to='phone_images/', null=True, blank=True)

    def __str__(self):
        return f"{self.brand} {self.model}"