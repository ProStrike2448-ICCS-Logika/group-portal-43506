from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import Choice, Poll, Vote


@login_required
def poll_list(request):
    polls = Poll.objects.all()
    return render(request, 'vote/poll_list.html', {'polls': polls})


@login_required
def poll_detail(request, pk):
    poll = get_object_or_404(Poll, pk=pk)
    user_voted = Vote.objects.filter(
        poll=poll,
        user=request.user
    ).exists()
    return render(
        request,
        'vote/poll_detail.html',
        {'poll': poll, 'user_voted': user_voted}
    )


@login_required
def poll_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description', '')
        if title:
            poll = Poll.objects.create(
                title=title,
                description=description,
                created_by=request.user
            )
            choices = request.POST.getlist('choices')
            for choice_text in choices:
                if choice_text.strip():
                    Choice.objects.create(
                        poll=poll,
                        choice_text=choice_text.strip()
                    )
            return redirect('vote:poll_list')

    return render(request, 'vote/poll_form.html')


@login_required
def poll_delete(request, pk):
    poll = get_object_or_404(Poll, pk=pk)
    if poll.created_by == request.user or request.user.is_superuser:
        poll.delete()
    return redirect('vote:poll_list')


@login_required
def logout_view(request):
    logout(request)
    return redirect('vote:poll_list')