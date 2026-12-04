from core.models import Organizer, Volunteer

# Auto adds organizer and volunteer booleans to every template for role specific content
def roles(request):
    # Logged-out users have no role, so return false for both
    if not request.user.is_authenticated:
        return {"is_organizer": False, "is_volunteer": False}
    return {
        "is_organizer": Organizer.objects.filter(user_id=request.user.id).exists(),
        "is_volunteer": Volunteer.objects.filter(user_id=request.user.id).exists(),
    }