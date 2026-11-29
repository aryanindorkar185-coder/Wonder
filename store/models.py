from django.db import models
class Product(models.Model):
    name = models.CharField(max_length=120)
    category = models.CharField(max_length=40)
    price = models.PositiveIntegerField()
    original_price = models.PositiveIntegerField()
    color = models.CharField(max_length=7, default="#e9d9c7")
    accent = models.CharField(max_length=7, default="#252525")
    label = models.CharField(max_length=30, default="NEW")
    description = models.TextField(blank=True)
    is_featured = models.BooleanField(default=True)
    def __str__(self): return self.name
