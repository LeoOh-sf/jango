from django.db import models

# Create your models here.
class Bakery(models.Model):
    name = models.CharField(max_length=20)
    rating = models.FloatField()
    address = models.TextField()
    opening_time = models.DateTimeField()
    closing_time = models.DateTimeField()

    def __str__(self):
        return f'{self.name} ({self.rating}/10)'