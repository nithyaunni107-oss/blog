from django.shortcuts import render, redirect, get_object_or_404
from .models import BlogPost

def index(request):
    posts = BlogPost.objects.all().order_by('-created_date')
    return render(request, 'index.html', {'posts': posts})

def add_post(request):
    if request.method == 'POST':
        BlogPost.objects.create(
            title=request.POST['title'],
            author=request.POST['author'],
            content=request.POST['content'],
            image=request.FILES.get('image')
        )
        return redirect('index')
    return render(request, 'add_edit.html')

def view_post(request, id):
    post = get_object_or_404(BlogPost, id=id)
    return render(request, 'view.html', {'post': post})

def edit_post(request, id):
    post = get_object_or_404(BlogPost, id=id)
    if request.method == 'POST':
        post.title = request.POST['title']
        post.author = request.POST['author']
        post.content = request.POST['content']
        if request.FILES.get('image'):
            post.image = request.FILES['image']
        post.save()
        return redirect('index')
    return render(request, 'add_edit.html', {'post': post})

def delete_post(request, id):
    post = get_object_or_404(BlogPost, id=id)
    post.delete()
    return redirect('index')
