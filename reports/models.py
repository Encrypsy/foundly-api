from django.db import models

from categories.models import Categories
from locations.models import Location

# Create your models here.
class ItemReport(models.Model):
    class ReportType(models.TextChoices):
        FOUND = 'found', 'found'
        LOST = 'lost', 'lost'
    
    class Status(models.TextChoices):
        ACTIVE = 'active', 'active'
        RESOLVED = 'resolved', 'resolved'
        CANCELLED = 'cancelled', 'cancelled'
        
    item_name = models.CharField(max_length=150, null=False, blank=False)
    description = models.TextField()
    color = models.CharField(max_length=50)
    report_type = models.CharField(
        max_length=20,
        choices=ReportType.choices,
        default=ReportType.LOST
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        
    )
    event_date = models.DateTimeField()
    category = models.ForeignKey(
        Categories,
        on_delete=models.PROTECT,
        related_name='item_reports'
    )
    location = models.ForeignKey(
        Location,
        on_delete=models.PROTECT,
        related_name='item_reports'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        
    def __str__(self):
        return f'{self.item_name} - {self.report_type}'