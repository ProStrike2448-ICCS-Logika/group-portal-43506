from django import forms
from .models import Project


class ProjectForm(forms.ModelForm):

  class Meta:
    model = Project
    fields = ['title', 'description', 'technologies', 'image', 'project_url']
    widgets = {
        'title': forms.TextInput(
            attrs={'placeholder': 'Введіть назву вашого проєкту'}
        ),
        'description': forms.Textarea(
            attrs={'placeholder': 'Розкажіть, що робить цей проєкт...'}
        ),
        'technologies': forms.TextInput(
            attrs={'placeholder': 'Python, Django, Bootstrap...'}
        ),
        'project_url': forms.URLInput(
            attrs={'placeholder': 'https://github.com/...'}
        ),
    }