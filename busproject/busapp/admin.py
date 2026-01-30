from django.contrib import admin
from .models import Bus

# Optional: customize admin list display
class BusAdmin(admin.ModelAdmin):
    list_display = ('id', 'uname', 'age', 'gender', 'start_from', 'stop_to', 'amount', 'ticket_date')
    list_filter = ('gender', 'start_from', 'stop_to')
    search_fields = ('uname', 'start_from', 'stop_to')

# Register the model with admin site
admin.site.register(Bus, BusAdmin)
