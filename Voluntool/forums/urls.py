from django.urls import path
from . import views 

#Designates that the urlpatterns below are inside the forums app
app_name = 'forums' 

urlpatterns = [
    path('', views.forums_list, name="list"),
    #Goes to specific post page based on slug using path converter
    path('<slug:slug>', views.forums_page, name="page"), 
    path('create/', views.forums_create, name="create"),

]