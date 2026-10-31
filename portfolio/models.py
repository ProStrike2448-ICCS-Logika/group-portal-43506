from django.db import models


class Project(models.Model):
  title = models.CharField(max_length=200, verbose_name="Назва проекту")
  description = models.TextField(verbose_name="Опис")
  image = models.ImageField(upload_to='portfolio/', blank=True, null=True, verbose_name="Зображення")
  project_url = models.URLField(blank=True, null=True, verbose_name="Посилання")
  created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата створення")

  def __str__(self):
    return self.title