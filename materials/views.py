from django.views import generic
from django.urls import reverse_lazy
from django.forms import BaseModelForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpRequest, HttpResponseRedirect
from django.shortcuts import redirect, get_object_or_404

from . import forms, models


class MaterialListView(generic.ListView):
    model = models.Material
    template_name = 'materials/material_list.html'
    context_object_name = 'materials'

    def get_queryset(self):
        queryset = super().get_queryset()
        material_type = self.request.GET.get('material_type')
        if material_type:
            queryset = queryset.filter(material_type=material_type)
        return queryset


class MaterialDetailView(generic.DetailView):
    model = models.Material
    template_name = 'materials/material_detail.html'
    context_object_name = 'material'


class MaterialCreateView(generic.CreateView):
    model = models.Material
    form_class = forms.MaterialForm
    template_name = 'materials/material_form.html'
    success_url = reverse_lazy('materials:material_list')

    def form_valid(self, form: BaseModelForm):
        return super().form_valid(form)


class MaterialUpdateView(generic.UpdateView):
    model = models.Material
    form_class = forms.MaterialForm
    template_name = 'materials/material_form.html'


class MaterialDeleteView(generic.DeleteView):
    model = models.Material
    context_object_name = 'material'
    template_name = 'materials/material_confirm_delete.html'
    success_url = reverse_lazy('materials:material_list')