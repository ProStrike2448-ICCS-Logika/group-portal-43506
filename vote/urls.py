from django.urls import path

from . import views

urlpatterns = [
    path('', views.poll_list, name='poll_list'),
    path('poll/create/', views.poll_create, name='poll_create'),
    path('poll/<int:pk>/', views.poll_detail, name='poll_detail'),
    path('poll/<int:pk>/delete/', views.poll_delete, name='poll_delete'),
    path('logout/', views.logout_view, name='logout'),
]