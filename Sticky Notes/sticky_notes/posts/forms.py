from django import forms
from .models import Post


class PostForm(forms.ModelForm):
    '''form for creating and updating post objects'''
    class Meta:
        model = Post
        fields = ['title', 'content', 'author']
