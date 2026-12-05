from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import redirect, render
from core.models import Organizer
from .forms import PostForm
from .models import Post



def forums_list(request):
    # Gets all post instances, sorts in decending order by date posted
    forums = Post.objects.all().order_by('-date') 
    # forums needs to be a dictionary
    return render(request, 'forums/forums_list.html', { 'forums': forums})

def forums_page(request, slug):
    forum = Post.objects.get(slug=slug)
    return render(request, 'forums/forums_page.html', { 'forum': forum}) 

@login_required
def forums_create(request):
    organizer = Organizer.objects.filter(user_id=request.user.id).first()
    if organizer is None:
        return HttpResponseForbidden("Only organizers can create forums.")

    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            forum = form.save(commit=False)
            forum.creator = organizer
            forum.save()
            return redirect("forums:list")
    else:
        form = PostForm()
    return render(request, "forums/forums_create.html", {"form": form})