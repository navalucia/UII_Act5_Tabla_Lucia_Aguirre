from django.contrib import admin

# Register your models here.
from .models import Membresia

#Registrar el modelo Membresia en el admin 
admin.site.register(Membresia)