from django.contrib import admin
from .models import Location, Agent, Weapon, WeaponMovement

admin.site.register(Location)
admin.site.register(Agent)
admin.site.register(Weapon)
admin.site.register(WeaponMovement)
