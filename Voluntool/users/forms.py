from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

# Different roles for different users
# Modified form for users to sign up
class RoleSignUpForm(UserCreationForm):
    ROLE_CHOICES = [
        ('volunteer', 'Volunteer'),
        ('organizer', 'Organizer'),
    ]

    # fields for user info
    first_name = forms.CharField(max_length=100, required=True)
    last_name = forms.CharField(max_length=100, required=True)
    email = forms.EmailField(max_length=254, required=True)
    role = forms.ChoiceField(
        choices=ROLE_CHOICES, # volunteer, organizer
        widget=forms.RadioSelect, # add radio button so user can choose between volunteer/organizer
        required=True, # need to choose
    )
    # need to input company name if registering as an organizer
    company_name = forms.CharField(
        max_length=50,
        required=False,
        help_text="Required if registering as an Organizer.",
    )

    # Fields to show on the form and use to authenticate user
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'last_name', 'email')

    # Need this so form doesn't pass an empty company_name field
    def clean(self):
        cleaned_data = super().clean()
        # get role and company_name field
        role = cleaned_data.get('role')
        company_name = cleaned_data.get('company_name')

        # if selected role is organizer and company_name field is empty, block form submission
        if role == 'organizer' and not company_name:
            self.add_error('company_name', 'Company name is required for organizers.')

        return cleaned_data