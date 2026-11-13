from django import forms

from .models import Material


class MaterialForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = ['title', 'description', 'material_type', 'file', 'url']


class MaterialFilterForm(forms.Form):
    material_type = forms.ChoiceField(
        choices=[('', 'Усі матеріали')] + list(Material.MATERIAL_TYPES),
        required=False,
        label='Тип матеріалу',
        widget=forms.Select(attrs={'class': 'form-select'}),
    )
    
