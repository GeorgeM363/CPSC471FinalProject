from django.urls import path
from . import views 

#Designates that the urlpatterns below are inside the posts app
app_name = 'posts' 

urlpatterns = [
    path('', views.posts_list, name="list"),
    #Goes to specific post page based on slug using path converter
    path('<slug:slug>', views.post_page, name="page"), 
    path('create/', views.post_create, name="post_create"),

]