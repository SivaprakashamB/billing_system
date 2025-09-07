from django.contrib import admin
from .models import Products, Customer, Purchase, PurchaseItem

admin.site.register(Products)
admin.site.register(Customer)
admin.site.register(Purchase)
admin.site.register(PurchaseItem)
