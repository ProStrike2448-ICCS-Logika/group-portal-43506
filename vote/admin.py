from django.contrib import admin
from .models import Choice, Poll, Vote


class ChoiceInline(admin.TabularInline):
  model = Choice
  extra = 3


@admin.register(Poll)
class PollAdmin(admin.ModelAdmin):
  list_display = ("title", "created_by", "created_at")
  inlines = [ChoiceInline]


admin.site.register(Choice)


@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
  list_display = ("user", "poll", "choice", "voted_at")
  list_filter = ("poll",)