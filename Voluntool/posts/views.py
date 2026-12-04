from django.shortcuts import render
from .models import Post



def posts_list(request):
    #Gets all post instances, sorts in decending order by date posted
    posts = Post.objects.all().order_by('-date') 
    #posts needs to be a dictionary
    return render(request, 'posts/posts_list.html', { 'posts': posts})

def post_page(request, slug):
    post = Post.objects.get(slug=slug)
    return render(request, 'posts/post_page.html', { 'post': post}) 

def post_create(request):
    return render(request, 'posts/post_create.html')