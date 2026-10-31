from django.urls import path

from . import views


app_name = 'forum'


urlpatterns = [
    # Threads
    path('threads/', views.ThreadListView.as_view(), name='thread_list'),
    path('threads/create/', views.ThreadCreateView.as_view(), name='thread_create'),
    path('threads/<int:pk>/', views.ThreadDetailView.as_view(), name='thread_detail'),
    path('threads/<int:pk>/update/', views.ThreadUpdateView.as_view(), name='thread_update'),
    path('threads/<int:pk>/delete/', views.ThreadDeleteView.as_view(), name='thread_delete'),

    # Posts
    path('posts/', views.PostListView.as_view(), name='post_list'),
    path('threads/<int:thread_pk>/posts/create/', views.PostCreateView.as_view(), name='post_create'),
    path('posts/<int:pk>/', views.PostDetailView.as_view(), name='post_detail'),
    path('posts/<int:pk>/update/', views.PostUpdateView.as_view(), name='post_update'),
    path('posts/<int:pk>/delete/', views.PostDeleteView.as_view(), name='post_delete'),

    # Comments
    path('posts/<int:post_pk>/comments/create/', views.CommentCreateView.as_view(),name='comment_create'),
    path('comments/<int:pk>/update/',views.CommentUpdateView.as_view(), name='comment_update'),
    path('comments/<int:pk>/delete/',views.CommentDeleteView.as_view(), name='comment_delete'),
]