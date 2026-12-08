from django.db import models

# Create your models here.

class User(models.Model):
    user_id = models.IntegerField(primary_key=True)
    email = models.EmailField(max_length=254, unique=True)
    password = models.CharField(max_length=128)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    @property
    def is_organizer(self):
        return hasattr(self, "organizer")
    @property
    def is_volunteer(self):
        return hasattr(self, "volunteer")
    @property
    def get_id(self):
        return self.user_id
class Volunteer(models.Model):
    #OneToOneField method adds _id suffix to user
    user = models.OneToOneField(
        User, 
        on_delete=models.CASCADE, 
        primary_key=True)

class Organizer(models.Model):
    user = models.OneToOneField(
        User, 
        on_delete=models.CASCADE,
        primary_key=True)
    company_name = models.CharField(max_length=50)
    #null and blank allow the rating field to be null
    rating = models.IntegerField(null=True, blank=True)


