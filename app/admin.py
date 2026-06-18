from django.contrib import admin
from app.models import CustomUser
from app.models import School, Student

# Register your models here.
admin.site.register(CustomUser)
admin.site.register(School)
admin.site.register(Student)