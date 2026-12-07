from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.event_list, name='event_list'),
    path('new/', views.create_event, name='create_event'),
    path('<int:event_id>/', views.event_detail, name='event_detail'),
    path('<int:event_id>/add_shift/', views.add_shift, name='add_shift'),
    path('<int:event_id>/pick/<int:shift_id>/', views.pick_shift, name='pick_shift'),
    path('<int:event_id>/drop/<int:shift_id>/', views.drop_shift, name='drop_shift'),
    path('mine/', views.my_events, name='my_events'),
    path('<int:event_id>/shift/<int:shift_id>/attendance/', views.shift_attendance, name='shift_attendance'),
    path('<int:event_id>/shift/<int:shift_id>/attendance/<int:volunteer_id>/', views.mark_attendance, name='mark_attendance'),
    path('history/', views.my_history, name='my_history'),
]