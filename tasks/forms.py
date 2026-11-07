from django.forms import ChoiceField, DateTimeInput, Form, ModelForm, Select

from .models import Task


class CreateTaskForm(ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'desc', 'status', 'priority', 'due_to']
        widgets = {'due_to': DateTimeInput(attrs={'type': 'datetime-local'})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs['class'] = 'form-control'


class TaskFilterForm(Form):
    status = ChoiceField(
        choices=[('', 'Будь-який статус')] + list(Task.STATUS_CHOICES),
        required=False,
        widget=Select(attrs={'class': 'form-select'}),
        label='Статус',
    )

    priority = ChoiceField(
        choices=[('', 'Будь-який пріоритет')] + list(Task.PRIORITY_CHOICES),
        required=False,
        widget=Select(attrs={'class': 'form-select'}),
        label='Пріоритет',
    )
