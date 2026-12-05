from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.event_list, name='event_list'),
    path('new/', views.create_event, name='create_event'),
    path('<int:event_id>/', views.event_detail, name='event_detail'),
    path('<int:event_id>/add_shift/', views.add_shift, name='add_shift'),
]