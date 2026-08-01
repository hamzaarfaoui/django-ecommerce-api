from django.contrib import admin
from .models import Login

# Register your models here.
admin.site.register(Login)
admin.site.site_header = "My site Dashboard"
admin.site.site_title = "My site"
admin.site.index_title = "Welcome to My site"
