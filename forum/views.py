from django.urls import reverse_lazy
from django.views import generic
from django.shortcuts import get_object_or_404
from .forms import ThreadForm, PostForm, CommentForm
from .models import Thread, Post, Comment


#Thread Views
class ThreadListView(generic.ListView):
    model = Thread
    template_name = 'forum/thread_list.html'
    context_object_name = 'threads'
    paginate_by = 10  # Кількість тем на сторінку


class ThreadDetailView(generic.DetailView):
    model = Thread
    template_name = 'forum/thread_detail.html'
    context_object_name = 'thread'


class ThreadCreateView(generic.CreateView):
    model = Thread
    form_class = ThreadForm
    template_name = 'forum/thread_create.html'
    success_url = reverse_lazy('forum:thread_list')


class ThreadUpdateView(generic.UpdateView):
    model = Thread
    form_class = ThreadForm
    template_name = 'forum/thread_update.html'
    success_url = reverse_lazy('forum:thread_list')


class ThreadDeleteView(generic.DeleteView):
    model = Thread
    template_name = 'forum/thread_delete.html'
    success_url = reverse_lazy('forum:thread_list')


#Post Views
class PostListView(generic.ListView):
    model = Post
    template_name = 'forum/post_list.html'
    context_object_name = 'posts'
    paginate_by = 10  # Кількість тем на сторінку


class PostDetailView(generic.DetailView):
    model = Post
    template_name = 'forum/post_detail.html'
    context_object_name = 'post'


class PostCreateView(generic.CreateView):
    model = Post
    form_class = PostForm
    template_name = 'forum/post_create.html'

    def dispatch(self, request, *args, **kwargs):
        get_object_or_404(Thread, pk=kwargs['thread_pk'])
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.thread_id = self.kwargs['thread_pk']
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy(
            'forum:thread_detail',
            kwargs={'pk': self.object.thread_id},
        )


class PostUpdateView(generic.UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'forum/post_update.html'
    success_url = reverse_lazy('forum:post_list')


class PostDeleteView(generic.DeleteView):
    model = Post
    template_name = 'forum/post_delete.html'
    success_url = reverse_lazy('forum:post_list')
