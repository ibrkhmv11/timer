from django.contrib import admin
from .models import ChronoHub

class ChronoHubAdmin(admin.ModelAdmin):
    list_display = ('watch_name', 'mechanism_type', 'price_USD')
    list_filter = ('watch_name', 'mechanism_type')
    search_fields = ('watch_name', 'mechanism_type')

admin.site.register(ChronoHub, ChronoHubAdmin)