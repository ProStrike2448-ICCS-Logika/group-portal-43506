from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import get_object_or_404, redirect, render
from .models import Choice, Poll, Vote


def is_admin_or_moderator(user):
  return (
      user.is_authenticated
      and (user.is_staff or user.groups.filter(name="Moderators").exists())
  )


@login_required
def poll_list(request):
  polls = Poll.objects.all().order_by("-created_at")
  return render(request, "vote/poll_list.html", {"polls": polls})


@login_required
def poll_detail(request, pk):
  poll = get_object_or_404(Poll, pk=pk)

  user_vote = Vote.objects.filter(poll=poll, user=request.user).first()
  selected_choice_id = user_vote.choice.id if user_vote else None

  if request.method == "POST":
    choice_id = request.POST.get("choice")
    if choice_id:
      choice = get_object_or_404(Choice, pk=choice_id, poll=poll)
      Vote.objects.update_or_create(
          poll=poll, user=request.user, defaults={"choice": choice}
      )
      return redirect("poll_detail", pk=poll.pk)

  results = []
  total_votes = Vote.objects.filter(poll=poll).count()
  for choice in poll.choices.all():
    votes_count = Vote.objects.filter(choice=choice).count()
    percent = (
        (votes_count / total_votes * 100) if total_votes > 0 else 0
    )
    results.append(
        {
            "choice": choice,
            "votes_count": votes_count,
            "percent": round(percent, 1),
        }
    )

  context = {
      "poll": poll,
      "results": results,
      "total_votes": total_votes,
      "selected_choice_id": selected_choice_id,
  }
  return render(request, "vote/poll_detail.html", context)


@user_passes_test(is_admin_or_moderator)
def poll_create(request):
  if request.method == "POST":
    title = request.POST.get("title")
    description = request.POST.get("description")
    choices_text = request.POST.getlist("choices")

    if title and choices_text:
      poll = Poll.objects.create(
          title=title, description=description, created_by=request.user
      )
      for text in choices_text:
        if text.strip():
          Choice.objects.create(poll=poll, choice_text=text.strip())
      return redirect("poll_list")

  return render(request, "vote/poll_form.html")


@user_passes_test(is_admin_or_moderator)
def poll_delete(request, pk):
  poll = get_object_or_404(Poll, pk=pk)
  if request.method == "POST":
    poll.delete()
    return redirect("poll_list")
  return render(request, "vote/poll_confirm_delete.html", {"poll": poll})


def logout_view(request):
  logout(request)
  return redirect("poll_list")