from django.contrib import admin
from .models import Category, Product

admin.site.register(Category)
admin.site.register(Product)


# from django.contrib import admin
# from .models import Product, Category

# @admin.register(Product)
# class ProductAdmin(admin.ModelAdmin):
#     list_display = ('name', 'price', 'old_price', 'category')
#     list_filter = ('category',)

# admin.site.register(Category)
