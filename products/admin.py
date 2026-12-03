from django.contrib import admin
from .models import Product,Catogery

# Register your models here.
admin.site.register(Product)#for every table s is added at last in admin site
admin.site.register(Catogery)