from django.db import models


class Thread(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField(max_length=800, blank=True)
    created_at = models.DateTimeField(auto_now_add=True) 

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class Post(models.Model):
    thread = models.ForeignKey(Thread, on_delete=models.CASCADE, related_name='posts')
    # author = models.ForeignKey
    title = models.CharField(max_length=150)
    content = models.TextField(max_length=5000)
    created_at = models.DateTimeField(auto_now_add=True) 
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ["created_at"]
    
    def __str__(self):
        return self.title


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='replies')
    # author = models.ForeignKey
    content = models.TextField(max_length=3000)
    created_at = models.DateTimeField(auto_now_add=True) 
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["created_at"]

    def __str__(self):
        return self.content[:50]  # Поверне перші 50 символів коментаря