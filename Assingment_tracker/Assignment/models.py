from django.db import models
from django.conf import settings


# Create your models here.


class Assignment(models.Model):
    """Simple Assignment model for tracking student tasks and deadlines."""
    STATUS_PENDING = 'pending'
    STATUS_COMPLETED = 'completed'


    STATUS_CHOICES = (
        (STATUS_PENDING, 'Pending'),
        (STATUS_COMPLETED, 'Completed'),
    )


    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    course = models.CharField(max_length=255, blank=True)
    deadline = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='assignments')
    created_at = models.DateTimeField(auto_now_add=True)


    class Meta:
        ordering = ['deadline', 'created_at']


    def __str__(self):
        return f"{self.title} ({self.course})"


