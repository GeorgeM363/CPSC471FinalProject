from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.event_list, name='event_list'),
    path('new/', views.create_event, name='create_event'),
]