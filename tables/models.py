from django.db import models
from uuid import uuid4
from staffs.models import Staff
class Table(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)
    table_number = models.CharField(max_length=255)
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE)
    conditions = models.JSONField(null=True, blank=True) # ordered drink | ordered food

    is_reviewed = models.BooleanField(default=False)
    review_content = models.JSONField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta: 
        verbose_name = 'Table'
        verbose_name_plural = 'Tables'
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

    def __str__(self):
        return self.id