from django.views import generic
from django.urls import reverse_lazy


from . import forms, models


class MaterialListView(generic.ListView):
    model = models.Material
    template_name = 'materials/material_list.html'
    context_object_name = 'materials'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['filter_form'] = forms.MaterialFilterForm(self.request.GET)
        return ctx

    def get_queryset(self):
        queryset = super().get_queryset()
        filter_form = forms.MaterialFilterForm(self.request.GET)

        if filter_form.is_valid():
            material_type = filter_form.cleaned_data.get('material_type')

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
    template_name = 'materials/material_create.html'
    success_url = reverse_lazy('materials:material_list')

    def form_valid(self, form: forms.MaterialForm):
        return super().form_valid(form)


class MaterialUpdateView(generic.UpdateView):
    model = models.Material
    form_class = forms.MaterialForm
    template_name = 'materials/material_form.html'
    success_url = reverse_lazy('materials:material_list')


class MaterialDeleteView(generic.DeleteView):
    model = models.Material
    context_object_name = 'material'
    template_name = 'materials/material_confirm_delete.html'
    success_url = reverse_lazy('materials:material_list')
    