from core.models import Organizer, Volunteer

def roles(request):
    if not request.user.is_authenticated:
        return {"is_organizer": False, "is_volunteer": False}
    return {
        "is_organizer": Organizer.objects.filter(user_id=request.user.id).exists(),
        "is_volunteer": Volunteer.objects.filter(user_id=request.user.id).exists(),
    }