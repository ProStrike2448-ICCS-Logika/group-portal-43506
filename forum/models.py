from django.db import models


class Thread(models.Model):
    title = models.CharField(max_length=150)
    # author = models.ForeignKey
    created_at = models.DateTimeField(auto_now_add=True) 
    updated_at = models.DateTimeField(auto_now=True) 

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class Post(models.Model):
    thread = models.ForeignKey(Thread, on_delete=models.CASCADE)
    # author = models.ForeignKey
    content = models.TextField(max_length=800)
    created_at = models.DateTimeField(auto_now_add=True) 
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
            ordering = ["created_at"]
    
    def __str__(self):
        return f'{self.thread}'