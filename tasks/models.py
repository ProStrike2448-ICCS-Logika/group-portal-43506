from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse


class Task(models.Model):
    STATUS_CHOICES = (
        ('todo', 'До виконання'),
        ('in_progress', 'В процесі'),
        ('suspended', 'Відкладено'),
        ('done', 'Виконано'),
    )

    PRIORITY_CHOICES = (
        ('high', 'Високий'),
        ('medium', 'Середній'),
        ('low', 'Низький'),
    )

    title = models.CharField(max_length=256)
    desc = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='todo')
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    due_to = models.DateTimeField(null=True, blank=True)
    creator = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('tasks:detail', kwargs={'pk': self.pk})

    class Meta:
        ordering = ['due_to', 'priority']
        verbose_name = 'task'
        verbose_name_plural = 'tasks'
