from django.urls import path
from . import views 

#Designates that the urlpatterns below are inside the event_calendar app
app_name = 'event_calendar' 

urlpatterns = [
    path('', views.show_calendar, name="calendar"), # put the calendar in the page
    path('events/', views.calendar_events, name="events"), # JSON data of calendar events
]