from django.urls import path
from . import views 

#Designates that the urlpatterns below are inside the posts app
app_name = 'users' 

urlpatterns = [
    path('login/', views.login, name="login"),
    path('register/', views.register, name="register"),
    path('logout/', views.logout, name="logout"),
    path('signed_in', views.signed_in, name="signed_in"),
    path('signed_out', views.signed_out, name="signed_out"),
]