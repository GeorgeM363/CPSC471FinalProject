from .models import Volunteer, Organizer

# To help differentiate between a Volunteer and Organizer when viewing the website
# source: https://medium.com/dajngo/context-processor-in-django-62818f14d88f

# for displaying user at the top right in navbar
def navbar_profile(request):
    # no user is logged in
    if not request.user.is_authenticated:
        return {'display_name': ''}

    # check if the user is an organizer
    organizer = Organizer.objects.filter(user_id=request.user.id).first()
    if organizer:
        return {'display_name': organizer.company_name}
    # not an organizer, just display the name
    return {'display_name': f'{request.user.first_name} {request.user.last_name}'}