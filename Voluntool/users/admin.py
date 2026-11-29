from django.contrib import admin
from .models import Volunteer
from .models import Organizer

# Register your models here.
admin.site.register(Volunteer)
admin.site.register(Organizer)
