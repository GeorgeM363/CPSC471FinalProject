from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import redirect, render
from core.models import Organizer
from .forms import PostForm
from .models import Post



def posts_list(request):
    #Gets all post instances, sorts in decending order by date posted
    posts = Post.objects.all().order_by('-date') 
    #posts needs to be a dictionary
    return render(request, 'posts/posts_list.html', { 'posts': posts})

def post_page(request, slug):
    post = Post.objects.get(slug=slug)
    return render(request, 'posts/post_page.html', { 'post': post}) 

@login_required
def post_create(request):
    organizer = Organizer.objects.filter(user_id=request.user.id).first()
    if organizer is None:
        return HttpResponseForbidden("Only organizers can create posts.")

    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.creator = organizer
            post.save()
            return redirect("posts:list")
    else:
        form = PostForm()
    return render(request, "posts/post_create.html", {"form": form})