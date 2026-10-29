from django.urls import path

from . import views

urlpatterns = [
    path('threads/<int:thread_pk>/posts/create/', views.PostCreateView.as_view(), name='post_create'),
    
]