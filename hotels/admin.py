from django.contrib import admin
from .models import Hotel
# Register your models here.

@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = (
        'hotel_name',
        'hotel_owner',
        'hotel_city',
        'hotel_states',
        'hotel_contact',
        'is_active',
    )

    list_filter = ('hotel_city', 'hotel_states')

    search_fields = ('hotel_name', 'hotel_city')

    list_per_page = 10  