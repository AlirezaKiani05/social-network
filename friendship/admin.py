from django.contrib import admin
from .models import FriendShip

@admin.register(FriendShip)
class FriendShipAdmin(admin.ModelAdmin):
    list_display=['request_from','request_to','is_accepted','created_time']
    list_filter=['is_accepted']
    actions=False
    
    def has_add_permission(self, request):
        return False    
    def has_delete_permission(self, request,obj=None):
        return False
    def get_readonly_fields(self, request, obj=None):
       return ['request_from', 'request_to', 'created_time']
        
  
       
        
   
    

