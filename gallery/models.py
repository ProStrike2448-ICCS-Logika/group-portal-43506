from django.contrib.auth.models import User
from django.db import models


class GalleryItem(models.Model):
  MEDIA_TYPE_CHOICES = [
      ("image", "Фото"),
      ("video", "Відео"),
  ]

  user = models.ForeignKey(
      User, on_delete=models.CASCADE, verbose_name="Користувач"
  )
  title = models.CharField(
      max_length=200, verbose_name="Назва", blank=True, null=True
  )
  media_type = models.CharField(
      max_length=10,
      choices=MEDIA_TYPE_CHOICES,
      default="image",
      verbose_name="Тип матеріалу",
  )
  file = models.FileField(
      upload_to="gallery/uploads/", verbose_name="Файл (Фото або Відео)"
  )
  is_approved = models.BooleanField(
      default=False, verbose_name="Схвалено модератором"
  )
  created_at = models.DateTimeField(
      auto_now_add=True, verbose_name="Дата завантаження"
  )

  def __str__(self):
    return f"{self.get_media_type_display()} - {self.user.username}"

  class Meta:
    verbose_name = "Матеріал галереї"
    verbose_name_plural = "Матеріали галереї"