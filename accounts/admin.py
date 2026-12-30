from django.contrib import admin
from accounts.models import User

@admin.register(User)
class CustomUserAdmin(admin.ModelAdmin):
    # Admin panel ki list mein dikhne wale columns
    list_display = ('name', 'role', 'phone', 'email','is_staff', 'is_active')
    search_fields = ('email', 'name', 'phone')
    list_filter = ('role', 'is_staff', 'is_active')

    # Naya user banate waqt aur edit karte waqt fields ki ordering
    # Jis order mein yahan likhenge, admin mein bilkul usi order mein dikhega
    fields = ('name', 'phone', 'role', 'email','password', 'is_active', 'is_staff', 'is_superuser')

    # Password ko safely hash karke save karne ke liye zaroori logic
    # def save_model(self, request, obj, form, change):
    #     # Agar naya user ban raha hai OR password change kiya gaya hai
    #     if not change or 'password' in form.changed_data:
    #         obj.set_password(obj.password)
    #     super().save_model(request, obj, form, change)
    