from django import forms
from .models import Grade


class GradeForm(forms.ModelForm):
    class Meta:
        model = Grade
        fields = ['student', 'subject', 'value', 'date', 'comment']
        widgets = {'date': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d')}

    def clean_value(self):
        v = self.cleaned_data['value']
        if not 1 <= v <= 12:
            raise forms.ValidationError('Оцінка повинна бути від 1 до 12.')
        return v