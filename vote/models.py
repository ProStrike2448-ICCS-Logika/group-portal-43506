from django.contrib.auth.models import User
from django.db import models


class Poll(models.Model):
    title = models.CharField(max_length=200, verbose_name='Назва голосування')
    description = models.TextField(blank=True, verbose_name='Опис')
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name='Дата створення'
    )
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='polls',
        verbose_name='Створив',
    )

    def __str__(self):
        return self.title


class Choice(models.Model):
    poll = models.ForeignKey(
        Poll,
        on_delete=models.CASCADE,
        related_name='choices',
        verbose_name='Голосування',
    )
    choice_text = models.CharField(
        max_length=200, verbose_name='Варіант відповіді'
    )
    votes = models.IntegerField(default=0, verbose_name='Кількість голосів')

    def __str__(self):
        return self.choice_text


class Vote(models.Model):
    poll = models.ForeignKey(
        Poll, on_delete=models.CASCADE, verbose_name='Голосування'
    )
    choice = models.ForeignKey(
        Choice, on_delete=models.CASCADE, verbose_name='Вибір'
    )
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, verbose_name='Користувач'
    )
    voted_at = models.DateTimeField(
        auto_now=True, verbose_name='Дата голосування'
    )

    class Meta:
        unique_together = ('poll', 'user')

    def __str__(self):
        return f'{self.user.username} -> {self.choice.choice_text}'