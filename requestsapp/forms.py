from django import forms
from .models import MaintenanceRequest
from datetime import date

class MaintenanceRequestForm(forms.ModelForm):
    class Meta:
        model = MaintenanceRequest
        fields = '__all__'
        widgets = {
            'req_date': forms.DateInput(
                attrs={
                    'type': 'date',
                    'min': date.today().isoformat(),
                    'required': True
                }
            ),
            'priority': forms.Select(),
        }

    def clean_req_date(self):
        req_date = self.cleaned_data.get('req_date')
        if req_date < date.today():
            raise forms.ValidationError("Date cannot be before today.")
        return req_date
