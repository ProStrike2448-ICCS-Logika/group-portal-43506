from django.contrib.auth.models import User
from django.db import models


class Project(models.Model):
  author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='projects', verbose_name='Автор')
  title = models.CharField(max_length=200, verbose_name='Назва проєкту')
  description = models.TextField(verbose_name='Опис проєкту')
  technologies = models.CharField(max_length=200, blank=True, verbose_name='Технології (напр. Python, Django, HTML)')
  image = models.ImageField(upload_to='portfolio/', blank=True, null=True, verbose_name='Скріншот проєкту')
  project_url = models.URLField(blank=True, null=True, verbose_name='Посилання на проєкт / GitHub')
  created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата публікації')

  class Meta:
    ordering = ['-created_at']

  def __str__(self):
    return f'{self.title} ({self.author.username})'