from django.contrib import admin
from .models import Room, RoomCategory
# Register your models here.

@admin.register(RoomCategory)
class RoomCategoryAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'hotel',
        'base_price',
        'capacity',
    )
    
    fields=('hotel', 'name', 'base_price', 'capacity')

    list_filter = ('hotel', )
    search_fields = ('name', 'hotel_name')


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = (
        'room_number',
        'hotel',
        'floor',
    )

    fields =(
        'hotel',
        'category',
        'room_number',
        'floor',
        'status',
    )

    list_filter = ('hotel','status')
    search_fields = ('room_number',)
