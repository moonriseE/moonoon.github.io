from django.contrib import admin
from .models import Category, Command, Maininfo, Possibilities

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'priority')

@admin.register(Command)
class CommandAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'description', 'example')

@admin.register(Maininfo)
class CommandAdmin(admin.ModelAdmin):
    list_display = ('heder_a_1', 'icon', 'text_logo', 'logo', 'heder_a_2', 'heder_a_3', 'hero_info', 'addbutton', 'addbutton_link', 'add_bot_text_1', 'add_bot_text_2', 'footer_text')

@admin.register(Possibilities)
class CommandAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')