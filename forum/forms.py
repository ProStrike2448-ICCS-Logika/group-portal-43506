from django import forms

from .models import Thread, Post, Comment


class ThreadForm(forms.ModelForm):
    class Meta:
        model = Thread
        fields = ['title', 'description']
        labels = {
            'title': 'Назва теми',
            'description': 'Опис теми',
        }


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content']
        labels = {
            'title': 'Заголовок посту',
            'content': 'Зміст посту',
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
        labels = {
            'content': 'Коментар',
        }