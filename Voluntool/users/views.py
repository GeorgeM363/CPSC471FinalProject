from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login

# Create your views here.

def login(request):
    # Checks if form is submitted and is a post method
    if request.method == "POST":
        # Create authentication form with user credentials to validate
        form = AuthenticationForm(request, data=request.POST)
        # Log in and redirect if credentials are valid
        if form.is_valid():
            user = form.get_user()
            login(request, user) # log in - user credentials valid
            return redirect("posts:list")
    else:
        form = AuthenticationForm() 
    return render(request, 'users/login.html', {'form':form })

def register(request):
    #Checks if form is submitted and is a post method
    if request.method == "POST":
        #Creates user form with form validation
        form = UserCreationForm(request.POST)
        # Saves and redirects if form is valid
        if form.is_valid():
            form.save()
            return redirect("posts:list")
    else:
        form = UserCreationForm()
    return render(request, 'users/register.html', {'form':form})

def signed_in(request):
    return render(request, 'users/signed_in.html')

def signed_out(request):
    return render(request, 'users/signed_out.html')