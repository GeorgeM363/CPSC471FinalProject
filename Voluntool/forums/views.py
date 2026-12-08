from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.db import transaction
from django.utils import timezone
from django.shortcuts import redirect, render, get_object_or_404
from core.models import Organizer, Volunteer, Forum, User as CoreUser, Picks, Event
from .forms import ForumForm, MessageForm
from .models import Forum, Message



@login_required
def forums_list(request):
    is_org = Organizer.objects.filter(user_id=request.user.id).exists()
    is_vol = Volunteer.objects.filter(user_id=request.user.id).exists()

    if is_vol:
        event_ids = Picks.objects.filter(
            volunteer_id=request.user.id
        ).values_list("event_id", flat=True)
        forums = Forum.objects.filter(pk__in=event_ids)
    elif is_org:
        forums = Forum.objects.filter(creator_id=request.user.id)
    else:
        forums = Forum.objects.none()

    forums = list(forums.select_related("creator__user"))
    events = Event.objects.in_bulk([f.pk for f in forums])   # one query, {id: Event}
    labels = {"everyone": "Everyone", "organizers": "Organizers only"}

    for f in forums:
        f.event = events.get(f.pk)                            # what {{ forum.event.title }} reads
        f.get_permissions_display = labels.get(f.permissions, f.permissions)

    return render(request, "forums/forums_list.html", {"forums": forums})

@login_required
def forums_page(request, pk):
    forum = get_object_or_404(Forum, pk=pk)
    core_user = CoreUser.objects.get(pk=request.user.id)
    is_org = Organizer.objects.filter(user_id=request.user.id).exists()
    is_vol = Volunteer.objects.filter(user_id=request.user.id).exists()

    # Can view if user is an organizer that is part of the creator's company, which includes the creator
    if is_org:
        organizer = Organizer.objects.filter(user_id=request.user.id).first()
        allowed = organizer.company_name == forum.creator.company_name
    # Can view if user is a volunteer that signed up for the associated event
    elif is_vol:
        allowed = Picks.objects.filter(
            volunteer_id=request.user.id, event_id=forum.pk).exists()
    else:
        allowed = False

    if not allowed:
        return HttpResponseForbidden("You don't have access to this page.")
            

    # True if everyone may post, or if the user is an organizer
    can_post = forum.permissions == Forum.Permissions.EVERYONE or is_org
    # True if user is the owner of the forum



    is_owner = is_org and forum.creator_id == request.user.id
    if request.method == "POST":
        if not can_post:
            return HttpResponseForbidden("Only organizers can post in this forum.")
        form = MessageForm(request.POST)
        if form.is_valid():
            msg = form.save(commit=False)
            msg.forum = forum
            msg.sender = core_user
            msg.save(force_insert=True)
            return redirect("forums:page", pk=pk)
    else:
        form = Message()

    chat = forum.messages.select_related("sender")
    return render(request, "forums/forum_page.html", {
        "forum": forum,
        "chat": chat,
        "form": form,
        "can_post": can_post,    # passed to the template here
        "is_owner": is_owner,
    })

@login_required
def forums_create(request):
    organizer = Organizer.objects.filter(user_id=request.user.id).first()
    # Checks if user is an organizer
    if organizer is None:
        return HttpResponseForbidden("Only organizers can create forums.")

    # Checks if HTTP request was a form submission
    if request.method == "POST":
        form = ForumForm(request.POST)
        if form.is_valid():
            forum = form.save(commit=False)
            forum.creator = organizer
            forum.save()
            return redirect("forums:list")
    else:
        form = ForumForm()
    return render(request, "forums/forums_create.html", {"form": form})

from django.views.decorators.http import require_POST

@login_required
@require_POST
def forum_toggle_permissions(request, pk):
    forum = get_object_or_404(Forum, pk=pk)
    organizer = Organizer.objects.filter(user_id=request.user.id).first()

    # Only the organizer who created this forum may change it
    if organizer is None or forum.creator_id != organizer.pk:
        return HttpResponseForbidden("Only the forum's organizer can change permissions.")

    if forum.permissions == Forum.Permissions.EVERYONE:
        forum.permissions = Forum.Permissions.ORGANIZERS
    else:
        forum.permissions = Forum.Permissions.EVERYONE
    forum.save(update_fields=["permissions"])

    return redirect("forums:page", pk=pk)