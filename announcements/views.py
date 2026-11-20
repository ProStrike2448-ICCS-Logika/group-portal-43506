from django.contrib.auth.mixins import UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DeleteView, DetailView, UpdateView
from .models import Announcement


class AdminRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff


class AnnouncementListView(ListView):
    model = Announcement
    template_name = 'announcements/announcement_list.html'
    context_object_name = 'announcements'


class AnnouncementCreateView(AdminRequiredMixin, CreateView):
    model = Announcement
    fields = ['title', 'content']
    template_name = 'announcements/announcement_form.html'
    def get_success_url(self):
        return reverse_lazy('announcement_list')


class AnnouncementDeleteView(AdminRequiredMixin, DeleteView):
    model = Announcement
    template_name = 'announcements/announcement_confirm_delete.html'
    success_url = reverse_lazy('announcement_list')
    
    
class AnnouncementDetailView(DetailView):
    model = Announcement
    template_name = 'announcements/announcement_detail.html'
    context_object_name = 'announcement'
    
    def get_queryset(self):
        return Announcement.objects.filter(id=self.kwargs['pk'])
    
class AnnouncementUpdateView(AdminRequiredMixin, UpdateView):
    model = Announcement
    fields = ['title', 'content']
    template_name = 'announcements/announcement_form_update.html'
    def get_success_url(self):
        return reverse_lazy('announcement_list')
    
    context_object_name = 'announcement'

    