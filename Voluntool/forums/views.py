from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.db import transaction
from django.utils import timezone
from django.shortcuts import redirect, render, get_object_or_404
from core.models import Organizer, Forum, User as CoreUser
from .forms import ForumForm, MessageForm
from .models import Forum, Message



def forums_list(request):
    # Gets all post instances, sorts in decending order by date posted
    forums = Forum.objects.all()
    # forums needs to be a dictionary
    return render(request, 'forums/forums_list.html', { 'forums': forums})

@login_required
def forums_page(request, pk):
    forum = get_object_or_404(Forum, pk=pk)
    core_user = CoreUser.objects.get(pk=request.user.id)
    is_org = Organizer.objects.filter(user_id=request.user.id).exists()

    # Defined here: True if everyone may post, or if the user is an organizer
    can_post = forum.permissions == Forum.Permissions.EVERYONE or is_org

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