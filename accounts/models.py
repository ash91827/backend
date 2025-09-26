from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=150, unique=False, blank=True, null=True)
    is_chef = models.BooleanField(default=False)
    bio = models.TextField(max_length=500, blank=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True)
    date_joined = models.DateTimeField(auto_now_add=True)
    
    # Use email as the primary identifier
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []
    
    def __str__(self):
        return self.email

class ChefProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    culinary_specialty = models.CharField(max_length=100, blank=True)
    years_experience = models.IntegerField(default=0)
    certifications = models.TextField(blank=True)
    is_verified = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.user.email} - Chef Profile"