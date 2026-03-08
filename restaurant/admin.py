from django.contrib import admin
from .models import Menu
from .models import Booking
# Register your models here.
class MenuAdmin(admin.ModelAdmin):
    list_display = ['name','price','image']
admin.site.register(Menu)
admin.site.register(Booking)
