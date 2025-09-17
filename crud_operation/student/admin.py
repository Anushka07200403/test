from django.contrib import admin

# Register your models here.

from .models import studentinfo,employee
admin.site.register([studentinfo,employee])