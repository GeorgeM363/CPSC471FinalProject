from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import redirect, render, get_object_or_404
from core.models import Organizer
from .forms import ForumForm
from .models import Forum



def forums_list(request):
    # Gets all post instances, sorts in decending order by date posted
    forums = Forum.objects.all()
    # forums needs to be a dictionary
    return render(request, 'forums/forums_list.html', { 'forums': forums})

@login_required
def forums_page(request, pk):
    forum = get_object_or_404(Forum, pk=pk)
    return render(request, 'forums/forums_page.html', { 'forum': forum}) 

@login_required
def forums_create(request):
    organizer = Organizer.objects.filter(user_id=request.user.id).first()
    # Checks if user is an organizer
    if organizer is None:
        return HttpResponseForbidden("Only organizers can create forums.")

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