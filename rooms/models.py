from django.db import models
from hotels.models import Hotel

# Create your models here.

class RoomCategory(models.Model):
    ROOM_CHOICSE = (
        ('deluxe','Deluxe'),
        ('super deluxe','Super Deluxe'),
    )

    hotel = models.ForeignKey(Hotel,on_delete=models.CASCADE , related_name='room_categories')
    name = models.CharField("Categories", max_length=100, choices=ROOM_CHOICSE)
    description = models.TextField(blank=True)
    base_price = models.DecimalField(max_digits=10, decimal_places=2)
    capacity = models.PositiveIntegerField(default=2)
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name}{self.hotel}"


class Room(models.Model):
    STATUS_CHOICES = (
        ('available','Available'),
        ('occupide','Occupide'),
        ('maintenance','Maintenance')
    )

    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='rooms')

    category = models.ForeignKey(RoomCategory, on_delete=models.PROTECT, related_name='rooms')

    room_number = models.CharField(max_length=20)

    floor = models.PositiveIntegerField()

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='availabel')

    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['hotel','room_number'],
                name='unique_room_no_per_hotel'
                )
        ]

    def __str__(self):
        return f"{self.room_number}"
    






