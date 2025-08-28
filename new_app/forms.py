from django import forms

from new_app.models import Events




class DateInput(forms.DateInput):
    input_type = "date"

class Eventadd(forms.ModelForm):
    date=forms.DateField(widget=DateInput)

    class Meta:
        model = Events
        fields = '__all__'
