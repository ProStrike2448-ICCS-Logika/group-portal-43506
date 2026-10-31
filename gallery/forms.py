from django import forms
from .models import GalleryItem


class GalleryItemForm(forms.ModelForm):

  class Meta:
    model = GalleryItem
    fields = ["title", "media_type", "file"]
    widgets = {
        "title": forms.TextInput(attrs={"class": "form-control"}),
        "media_type": forms.Select(attrs={"class": "form-control"}),
    }