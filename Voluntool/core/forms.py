from django import forms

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