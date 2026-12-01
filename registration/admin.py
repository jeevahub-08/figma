
from django.contrib import admin
from .models import EventRegistration

@admin.register(EventRegistration)
class EventRegistrationAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'event_name', 'registered_at')
    search_fields = ('name', 'email', 'event_name')

