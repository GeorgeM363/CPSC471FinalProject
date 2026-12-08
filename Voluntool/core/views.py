from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db import connection, transaction
from django.db.models import Max
from django.utils import timezone

from django.http import HttpResponseForbidden
from core.models import Organizer
from forums.models import Forum, Message
from forums.forms import MessageForm


from .models import Organizer, Volunteer, Event, ManagesEvent, Shift, Picks, User, AttendanceRecord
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

    return render(request, 'core/event_list.html', {'events': events, 'my_shifts': my_shifts, 'my_shift_titles': {shift.event.title for shift in my_shifts}})


# organizer makes a new event
@login_required
def create_event(request):
    organizer = get_organizer(request)
    if not organizer:
        return HttpResponseForbidden("Only organizers can create events.")  # volunteers can't make events

    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data

            # Find the giggest id across both tables to the new id is free in each
            # Forum and Event share ID to connect them
            biggest_event = Event.objects.aggregate(Max('event_id'))['event_id__max'] or 0
            biggest_forum = Forum.objects.aggregate(Max('forum_id'))['forum_id__max'] or 0
            new_id = max(biggest_event, biggest_forum) + 1

            # both inserts happen together or not at all
            with transaction.atomic():
                event = Event.objects.create(
                    event_id=new_id,
                    creator=organizer,
                    title=data['title'],
                    description=data['description'],
                    start_date=data['start_date'],
                    end_date=data['end_date'],
                )
                # link the organizer to the event in MANAGES_EVENT
                ManagesEvent.objects.create(organizer=organizer, event=event)

                Forum.objects.create(
                    forum_id=new_id,
                    creator=organizer,
                    permissions=Forum.Permissions.EVERYONE,
                )
            return redirect('core:event_detail', event_id=event.event_id)
    else:
        form = EventForm()

    return render(request, 'core/event_create.html', {'form': form})

# one event and all its shifts
@login_required
def event_detail(request, event_id):
    event = get_object_or_404(Event, event_id=event_id)
    shifts = Shift.objects.filter(event=event).order_by('start_time')

    organizer = get_organizer(request)
    volunteer = get_volunteer(request)
    # only the organizer who made this event can add shifts
    is_owner = organizer is not None and event.creator == organizer

    # shift ids this volunteer already picked, so the page shows cancel instead of sign Up
    picked = []
    if volunteer:
        picked = list(Picks.objects.filter(volunteer=volunteer, event_id=event_id)
        .values_list('shift_id', flat=True))

    return render(request, 'core/event_detail.html', {
        'event': event,
        'shifts': shifts,
        'is_owner':is_owner,
        'volunteer': volunteer,
        'picked':picked,
        'shift_form':ShiftForm(event=event),
        'now': timezone.now(), # feed html time so it knows to display the cancel shift button or not
        'today': timezone.now().date() # feed html today's date to restrict organizer from creating more shifts if the event was before today
    })


# organizer adds a shift to their event
@login_required
def add_shift(request, event_id):
    event = get_object_or_404(Event, event_id=event_id)
    organizer = get_organizer(request)
    # only the owner can add shifts, and only by submitting the form
    if event.creator != organizer or request.method != 'POST':
        return redirect('core:event_detail', event_id=event_id)

    form = ShiftForm(request.POST)
    if form.is_valid():
        # shift is a weak entity so its id only has to be unique inside this event
        biggest = Shift.objects.filter(event=event).aggregate(Max('shift_id'))['shift_id__max'] or 0
        Shift.objects.create(
            shift_id=biggest + 1,
            event=event,
            start_time=form.cleaned_data['start_time'],
            end_time=form.cleaned_data['end_time'],
        )

    return redirect('core:event_detail', event_id=event_id)

# volunteer signs up for a shift
@login_required
def pick_shift(request, event_id, shift_id):
    volunteer = get_volunteer(request)

    if volunteer and request.method == 'POST':
        # calls the PickShift stored procedure in MySQL
        with connection.cursor() as cursor:
            cursor.callproc('PickShift', [volunteer.user_id, shift_id, event_id])

    return redirect('core:event_detail', event_id=event_id)

# volunteer cancels a shift
@login_required
def drop_shift(request, event_id, shift_id):
    volunteer = get_volunteer(request)
    if volunteer and request.method == 'POST':
        # calls the DropShift stored procedure in MySQL
        with connection.cursor() as cursor:
            cursor.callproc('DropShift', [volunteer.user_id, shift_id, event_id])

    return redirect('core:event_detail', event_id=event_id)

@login_required
def message_send(request, pk):
    forum = get_object_or_404(Forum, pk=pk)
    core_user = User.objects.get(pk=request.user.id)
    is_org = Organizer.objects.filter(user_id=request.user.id).exists()

    # Same permissions rule as the forum page
    if forum.permissions != Forum.Permissions.EVERYONE and not is_org:
        return HttpResponseForbidden("Only organizers can post in this forum.")
    
    if request.method == "POST":
        form = MessageForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                Message.objects.create(
                    forum=forum,
                    sender=core_user,
                    content=form.cleaned_data["content"],
                    time_stamp=timezone.now(),
                )
        else:
            print("FORM ERRORS:", form.errors)
    else:
        print("REQUEST WAS NOT POST")
        
    return redirect("forums:page", pk=pk)

# organizer's page with their own events
@login_required
def my_events(request):
    organizer = get_organizer(request)
    if not organizer:
        return redirect('core:event_list')  # only organizers have this page
    # for each event, count the shifts and how many sign ups it has so far
    event_rows = []
    for e in Event.objects.filter(creator=organizer).order_by('start_date'):
        event_rows.append({
            'event': e,
            'shift_count': Shift.objects.filter(event=e).count(),
            'signups': Picks.objects.filter(event_id=e.event_id).count(),
        })

    return render(request, 'core/my_events.html', {'event_rows': event_rows})
# organizer sees who signed up for a shift and marks if they attended
@login_required
def shift_attendance(request, event_id, shift_id):
    event = get_object_or_404(Event, event_id=event_id)

    # only the organizer who made the event can take attendance
    if event.creator != get_organizer(request):
        return redirect('core:event_detail', event_id=event_id)

    shift = get_object_or_404(Shift, shift_id=shift_id, event=event)

    # everyone who picked this shift, plus their status if it's already been marked
    rows = []
    for pick in Picks.objects.filter(event_id=event_id, shift_id=shift_id).select_related('volunteer__user'):
        record = AttendanceRecord.objects.filter(
            volunteer=pick.volunteer, event_id=event_id, shift_id=shift_id
        ).first()
        rows.append({
            'volunteer': pick.volunteer,
            'status': record.status if record else 'not marked',
        })

    return render(request, 'core/shift_attendance.html', {'event': event, 'shift': shift, 'rows': rows})


# saves attended/did not attend for one volunteer
@login_required
def mark_attendance(request, event_id, shift_id, volunteer_id):
    event = get_object_or_404(Event, event_id=event_id)

    if event.creator == get_organizer(request) and request.method == 'POST':
        status = request.POST.get('status')

        # only mark them if they actually signed up for this shift
        signed_up = Picks.objects.filter(
            volunteer_id=volunteer_id, event_id=event_id, shift_id=shift_id
        ).exists()

        # these are the only two values the Status ENUM in ATTENDANCE_RECORD allows
        if status in ('attended', 'did not attend') and signed_up:
            # calls the MarkAttendance stored procedure in MySQL
            with connection.cursor() as cursor:
                cursor.callproc('MarkAttendance', [volunteer_id, shift_id, event_id, status])

    return redirect('core:shift_attendance', event_id=event_id, shift_id=shift_id)


#volunteers past shifts and whether they attended
@login_required
def my_history(request):
    volunteer = get_volunteer(request)
    if not volunteer:
        return redirect('core:event_list')  #only volunteers have a history
    now = timezone.now()
    rows = []
    for pick in Picks.objects.filter(volunteer=volunteer):
        # only shifts that already ended count as history
        shift = Shift.objects.select_related('event').filter(
            shift_id=pick.shift_id, event_id=pick.event_id, end_time__lt=now
        ).first()

        if shift:
            record = AttendanceRecord.objects.filter(
                volunteer=volunteer, shift_id=pick.shift_id, event_id=pick.event_id
            ).first()
            rows.append({
                'shift': shift,
                'status': record.status if record else 'not marked',
            })

    # most recent shifts at the top
    rows.sort(key=lambda r: r['shift'].start_time, reverse=True)
    return render(request, 'core/my_history.html', {'rows': rows})