from django.shortcuts import render

# Create your views here.

def login(request):
    return render(request, 'users/login.html')

def register(request):
    return render(request, 'users/register.html')

def signed_in(request):
    return render(request, 'users/signed_in.html')

def signed_out(request):
    return render(request, 'users/signed_out.html')