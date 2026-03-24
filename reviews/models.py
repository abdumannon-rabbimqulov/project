from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator, MaxValueValidator
from orders.models import Order

User = get_user_model()

class Review(models.Model):
    """
    Review model for client feedback on services
    """
    # Review details
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name='review')
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews_given')
    service = models.ForeignKey('services.Service', on_delete=models.CASCADE, related_name='reviews')
    freelancer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews_received')
    
    # Rating and comment
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    comment = models.TextField(blank=True)
    
    # Review aspects
    communication_rating = models.IntegerField(
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="How responsive was the freelancer?"
    )
    quality_rating = models.IntegerField(
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="Quality of work delivered"
    )
    timeliness_rating = models.IntegerField(
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="Was the work delivered on time?"
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        unique_together = ['order', 'reviewer']
    
    def __str__(self):
        return f"Review by {self.reviewer.username} for {self.service.title}"
    
    def get_average_rating(self):
        """Calculate average of all aspect ratings"""
        return (self.communication_rating + self.quality_rating + self.timeliness_rating) / 3
