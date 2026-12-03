from django.contrib import admin
from core.models import User, Organizer, Volunteer

# Register your models here.
admin.site.register(User)
admin.site.register(Volunteer)
admin.site.register(Organizer)
