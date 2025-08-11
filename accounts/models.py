from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.hashers import make_password
# Create your models here.



class CustomUser(AbstractUser):
    ADMIN ='admin'
    EDITOR = 'editor'
    VIEWER = 'viewer'
    
    
    ROLE_CHOICES = [
        (ADMIN, 'Admin'),
        (EDITOR, 'Editor'),
        (VIEWER, 'Viewer'),
        
    ]
    
    role =models.CharField(max_length=10, choices=ROLE_CHOICES, default=VIEWER)
    email = models.EmailField(unique=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    
    def __str__(self):
        return self.email