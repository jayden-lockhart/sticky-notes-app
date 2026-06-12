from django.shortcuts import render, get_object_or_404, redirect
from .models import Post
from .forms import PostForm

# Create your views here.


def post_list(request):
    '''display list of all posts'''
    posts = Post.objects.all()
    context = {
        'posts': posts,
        'page_title': 'List of Posts',
    }
    return render(request, 'posts/post_list.html', context)


def post_details(request, pk):
    '''displays details of a specific post'''
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'posts/post_details.html', {'post': post})


def post_create(request):
    '''create new post'''
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.save()
            return redirect('post_list')
    else:
        form = PostForm()
    return render(request, 'posts/post_form.html', {'form': form})


def post_update(request, pk):
    '''update a post'''
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            post = form.save(commit=False)
            post.save()
            return redirect('post_list')
    else:
        form = PostForm(instance=post)
    return render(request, 'posts/post_form.html', {'form': form})


def post_delete(request, pk):
    '''delete a post'''
    post = get_object_or_404(Post, pk=pk)
    post.delete()
    return redirect('post_list')
