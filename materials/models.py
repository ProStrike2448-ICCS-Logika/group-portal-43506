from django.db import models


class Material(models.Model):
    MATERIAL_TYPES = [
        ('file', 'File'),
        ('image', 'Image'),
        ('youtube', 'YouTube'),
        ('link', 'Link'),
    ]

    title = models.CharField(max_length=150)
    description = models.TextField(max_length=800, blank=True)
    material_type = models.CharField(max_length=20, choices=MATERIAL_TYPES)
    file = models.FileField(upload_to='materials/', blank=True, null=True)
    url = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title
