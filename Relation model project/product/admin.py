from django.contrib import admin

# Register your models here.

from  . models import Product , Category

@admin.register(Product)
class productAdmin(admin.ModelAdmin):
    list_display = ['id' , 'name' , 'price' ,'category_id']

@admin.register(Category)
class categoryAdmin(admin.ModelAdmin):
    list_display =['id' , 'name']


