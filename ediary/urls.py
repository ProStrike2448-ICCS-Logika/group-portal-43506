from django.urls import path

from . import views

urlpatterns = [
    path('ediary/', views.ediary_view, name='ediary'),
    path('ediary/<int:entry_id>/', views.ediary_entry_detail, name='ediary_entry_detail')
    
]