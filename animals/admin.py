from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Animal, User, Vote

admin.site.register(User, UserAdmin)
admin.site.register(Animal)
admin.site.register(Vote)
