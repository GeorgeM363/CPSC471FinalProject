from django.db import models

# Create your models here.

#Posts for volunteer opportunities
class Post(models.Model):
    title = models.CharField(max_length=100)
    subtitle = models.CharField(max_length = 100)
    body = models.TextField()
    slug = models.SlugField()
    date = models.DateTimeField(auto_now_add=True)

    #Method to return title of a post
    def __str__(self): 
        return self.title