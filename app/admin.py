from django.contrib import admin
from .models import CoffeeShop, Menu, Cart, Payment

admin.site.register(CoffeeShop)
admin.site.register(Menu)
admin.site.register(Cart)
admin.site.register(Payment)
