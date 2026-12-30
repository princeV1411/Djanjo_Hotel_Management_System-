from django.db import models
from django.conf import settings

# Create your models here.

class Hotel(models.Model):
    hotel_owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='hotels')
    hotel_name = models.CharField(max_length=150)
    hotel_description = models.TextField(blank=True)
    hotel_address = models.TextField()
    hotel_city = models.CharField(max_length=100)
    hotel_states = models.CharField(max_length=100)
    hotel_pincode = models.CharField(max_length=10)
    hotel_contact = models.CharField(max_length=15)
    hotel_email = models.EmailField()
    hotel_images = models.ImageField(upload_to='hotels/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.hotel_name


    


    