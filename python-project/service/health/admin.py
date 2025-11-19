from django.contrib import admin
from .models import ClientProfile, Appointment, drug_delivery

@admin.register(ClientProfile)
class ClientProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone')  # Columns shown in admin list
    search_fields = ('user__username', 'phone')

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('user', 'doctor', 'date', 'time', 'created_at')
    list_filter = ('doctor', 'date')
    search_fields = ('user__username', 'doctor')


@admin.register(drug_delivery)
class drug_delivryAdmin(admin.ModelAdmin):
    list_display = ('user', 'supplier', 'date', 'time', 'date_delivered')
    list_filter = ('supplier', 'date')
    search_fields = ('user__username', 'supplier')

# Register your models here.
