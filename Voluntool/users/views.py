from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.db import transaction

from .forms import RoleSignUpForm
from core.models import User as CoreUser, Volunteer, Organizer

# Create your views here.

# user wants to log in
def login(request):
    # Checks if form is submitted and is a post method
    if request.method == "POST":
        # Create authentication form with user credentials to validate
        form = AuthenticationForm(request, data=request.POST)
        # Log in and redirect if credentials are valid
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user) # log in - user credentials valid
            return redirect("users:signed_in") # redirect to signed in succcess page
    else:
        form = AuthenticationForm() 
    return render(request, 'users/login.html', {'form':form })

# user wants to register
def register(request):
    #Checks if form is submitted and is a post method
    if request.method == "POST":
        #Creates user form with form validation
        form = RoleSignUpForm(request.POST)
        # Saves and redirects if form is valid
        if form.is_valid():

            # Either all different user insertions succeed together, or if an error occurs, all changes are undone to preventcorrupted data
            with transaction.atomic():
                auth_user = form.save() # get all info from the user since all fields are valid

                # create row for the user in USER table:
                core_user = CoreUser.objects.create(
                    user_id=auth_user.id,
                    email=auth_user.email,
                    password=auth_user.password,
                    first_name=auth_user.first_name,
                    last_name=auth_user.last_name,
                )

                # create either volunteer or organizer row for the user
                role = form.cleaned_data['role'] # get chosen role
                if role == 'volunteer':
                    Volunteer.objects.create(user=core_user) # pass through the user we already established
                elif role == 'organizer':
                    Organizer.objects.create(
                        user=core_user, # pass through the user we already established
                        company_name=form.cleaned_data['company_name'], # also put in company name
                    )

            auth_login(request, auth_user) # log the user in after signing up
            return redirect("users:signed_in") # redirect to login success page
    else:
        form = RoleSignUpForm() # show a blank form when the page is first loaded
    return render(request, 'users/register.html', {'form':form})

# log in success page
def signed_in(request):
    return render(request, 'users/signed_in.html')

# log out success page
def signed_out(request):
    return render(request, 'users/signed_out.html')

# user wants to log out
def logout(request):
    if request.method == "POST":
        auth_logout(request)
        return redirect("users:signed_out") # redirect to log out success page
    return redirect("users:signed_in") # user didn't click to log out, stay signed in