from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator

# User model extending Django's built-in User
class User(AbstractUser):
    """
    Extended User model with additional fields for freelance marketplace
    """
    ROLE_CHOICES = (
        ('client', 'Client'),
        ('freelancer', 'Freelancer'),
        ('both', 'Both Client and Freelancer'),
    )
    
    # User role
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='client')
    
    # Profile information
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    bio = models.TextField(max_length=500, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    
    # Location information
    country = models.CharField(max_length=100, blank=True)
    city = models.CharField(max_length=100, blank=True)
    
    # Freelancer specific fields
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    skills = models.TextField(blank=True, help_text="Comma-separated list of skills")
    
    # Rating and review information
    average_rating = models.DecimalField(
        max_digits=3, 
        decimal_places=2, 
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(5)]
    )
    total_reviews = models.IntegerField(default=0)
    
    # Account status
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'User'
        verbose_name_plural = 'Users'
    
    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.role})"
    
    def is_client(self):
        """Check if user can act as a client"""
        return self.role in ['client', 'both']
    
    def is_freelancer(self):
        """Check if user can act as a freelancer"""
        return self.role in ['freelancer', 'both']
