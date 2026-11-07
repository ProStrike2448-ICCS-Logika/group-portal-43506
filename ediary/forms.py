from django import forms
from .models import Grade, teacher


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
    
    
class TeacherForm(forms.ModelForm):
    class Meta:
        model = teacher
        fields = ['full_name', 'subject']
        
        
    def clean_full_name(self):
        full_name = self.cleaned_data['full_name']
        if not full_name.strip():
            raise forms.ValidationError('ПІБ вчителя не може бути порожнім.')
        return full_name 

        
        