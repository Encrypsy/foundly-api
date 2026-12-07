from django.db import models

# Create your models here.
class Location(models.Model):
    name = models.CharField(max_length=150)
    addres = models.TextField()
    city = models.CharField(max_length=150)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name