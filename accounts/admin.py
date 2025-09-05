from django.contrib import admin
from .models import Profile, Country


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display=['user','phone_number','country']
    search_fields=['user']
    
@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display=['name','is_active']
    search_fields=['name']    
    

