from django.shortcuts import render
from django.http import JsonResponse # need to return Http response object to display stuff in calendar
from django.urls import reverse # to make the link to an event page
from core.models import Event, Volunteer, Organizer, Picks, Shift, ManagesEvent
from datetime import timedelta

# Create your views here.

# render the calendar view from html file
def show_calendar(request):
    is_volunteer = False
    is_organizer = False

    # check if user is authenticated + organizer/volunteer
    if request.user.is_authenticated:
        is_volunteer = Volunteer.objects.filter(user_id=request.user.id).exists()
        is_organizer = Organizer.objects.filter(user_id=request.user.id).exists()

    # render page and give is_volunteer/organizer info to html so we can show the proper filter buttons
    return render(request, 'event_calendar/event_calendar.html', {
        'is_volunteer': is_volunteer,
        'is_organizer': is_organizer,
    })

# put postings and shifts in the calendar (if user is logged in as a volunteer)
def calendar_events(request):
    put = []

    filter_type = request.GET.get('filter', 'all') # we want to filter events shown in the calendar

    # put all event dates in the calendar
    if filter_type in ['all', 'events']:
        for e in Event.objects.all():

            # workaround for FullCalendar's exclusive end date behaviour
            end = e.end_date + timedelta(days=1)

            # get all events and put them in the calendar
            put.append({
                "title": f"EVENT - {e.title}",
                "start": e.start_date.isoformat(),
                "end": end.isoformat(),
                "color": "#214F32",  # set colour for event
                "url": reverse('core:event_detail', args=[e.event_id]),
            })

    # if a user is currently logged in and viewing the calendar, show their shifts in the calendar
    if request.user.is_authenticated:

        if filter_type in ['all', 'my_shifts']:
            # check if the user is a volunteer by getting their id
            volunteer = Volunteer.objects.filter(user_id=request.user.id).first()
            if volunteer:

                # check if this user signed up for any shifts (user "picked" a shift)
                # Select Picks row with matching volunteer id
                for pick in Picks.objects.filter(volunteer=volunteer):

                    # get the Shift with the matching event id and shift id for whatever shift the volunteer picked
                    # foreign key in Picks to Shift
                    shift = Shift.objects.select_related("event").filter(
                        shift_id=pick.shift_id,
                        event_id=pick.event_id
                    ).first()

                    # if this Shift exists, add it to the calendar
                    if shift:
                        put.append({
                            "title": f"SHIFT - {shift.event.title}",
                            "start": shift.start_time.isoformat(),
                            "end": shift.end_time.isoformat(),
                            "color": "#65BEE2",  # set colour for shifts
                            "url": reverse('core:event_detail', args=[shift.event.event_id]),
                        })

        if filter_type in ['all', 'managed_shifts']:
            # check if the user is an organizer by getting their id
            organizer = Organizer.objects.filter(user_id=request.user.id).first()
            if organizer:

                # loop through each event this organizer manages
                for managed in ManagesEvent.objects.filter(organizer=organizer):

                    # get all the shifts belonging to this managed event and add it to the calendar
                    for shift in Shift.objects.select_related("event").filter(event_id=managed.event_id):
                        put.append({
                            "title": f"SHIFT - {shift.event.title}",
                            "start": shift.start_time.isoformat(),
                            "end": shift.end_time.isoformat(),
                            "color": "#3F9760",
                            "type": "managed_shift",
                            "url": reverse('core:event_detail', args=[shift.event.event_id]),
                        })


    return JsonResponse(put, safe=False) # calendar items converted to JSON