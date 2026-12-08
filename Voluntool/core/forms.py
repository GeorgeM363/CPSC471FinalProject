from django import forms
from django.utils import timezone

#Form for organizers to make an event
class EventForm(forms.Form):
    title = forms.CharField(max_length=40)
    description = forms.CharField(max_length=300, required=False, widget=forms.Textarea)
    # type 'date' gives a calendar picker so users don't have to type the date
    start_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    end_date = forms.DateField(widget=forms.DateInput(attrs={'type':'date'}))
    # end date can't be before the start date
    def clean(self):
        cleaned_data = super().clean()
        start = cleaned_data.get('start_date')
        end = cleaned_data.get('end_date')
        if start and end and end < start:
            self.add_error('end_date', 'End date can not be before the start date.')
        return cleaned_data

    # grey out dates before today in front-end
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        today = timezone.now().date().isoformat()
        self.fields['start_date'].widget.attrs['min'] = today # grey out any date earlier than today
        self.fields['end_date'].widget.attrs['min'] = today # grey out any date earlier than today


# Form for adding a shift to an event
class ShiftForm(forms.Form):
    # datetime local gives a date and time picker
    start_time = forms.DateTimeField(widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}))
    end_time = forms.DateTimeField(widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}))

    # shift has to end after it starts
    def clean(self):
        cleaned_data = super().clean()
        start = cleaned_data.get('start_time')
        end = cleaned_data.get('end_time')
        if start and end and end <= start:
            self.add_error('end_time', 'Shift has to end after it starts.')
        return cleaned_data

    # grey out dates/times outside the event dates
    def __init__(self, *args, event=None, **kwargs):
        super().__init__(*args, **kwargs)
        if event:
            min_str = f"{event.start_date}T00:00" # get event start date, adding start time
            max_str = f"{event.end_date}T23:59" # get event end date, adding end time
            self.fields['start_time'].widget.attrs['min'] = min_str # grey out any date earlier than event start date
            self.fields['start_time'].widget.attrs['max'] = max_str # grey out any date later than event end date
            self.fields['end_time'].widget.attrs['min'] = min_str # grey out any date earlier than event start date
            self.fields['end_time'].widget.attrs['max'] = max_str # grey out any date later than event end date