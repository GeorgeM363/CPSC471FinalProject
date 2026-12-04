from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db import connection, transaction
from django.db.models import Max

from .models import Organizer, Volunteer, Event, ManagesEvent, Shift, Picks
from .forms import EventForm, ShiftForm


# get the organizer row for whoever is logged in (None if they're not an organizer)
def get_organizer(request):
    return Organizer.objects.filter(user_id=request.user.id).first()

# get the volunteer row for whoever is logged in (None if they're not a volunteer)
def get_volunteer(request):
    return Volunteer.objects.filter(user_id=request.user.id).first()


# list of all events
@login_required
def event_list(request):
    events = Event.objects.all().order_by('start_date')

    # if a volunteer is logged in, also show the shifts they signed up for
    my_shifts = []
    volunteer = get_volunteer(request)
    if volunteer:
        for pick in Picks.objects.filter(volunteer=volunteer):
            # PICKS stores shift_id and event_id as plain ints so we look the shift up ourselves
            shift = Shift.objects.filter(shift_id=pick.shift_id, event_id=pick.event_id).first()
            if shift:
                my_shifts.append(shift)

    return render(request, 'core/event_list.html', {'events': events, 'my_shifts': my_shifts})


# organizer makes a new event
@login_required
def create_event(request):
    organizer = get_organizer(request)
    if not organizer:
        return redirect('core:event_list')  # volunteers can't make events

    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data

            # EVENT doesn't auto increment so find the biggest id and add 1
            biggest = Event.objects.aggregate(Max('event_id'))['event_id__max'] or 0

            # both inserts happen together or not at all
            with transaction.atomic():
                event = Event.objects.create(
                    event_id=biggest + 1,
                    creator=organizer,
                    title=data['title'],
                    description=data['description'],
                    start_date=data['start_date'],
                    end_date=data['end_date'],
                )
                # link the organizer to the event in MANAGES_EVENT
                ManagesEvent.objects.create(organizer=organizer, event=event)

            return redirect('core:event_list')
    else:
        form = EventForm()

    return render(request, 'core/event_create.html', {'form': form})