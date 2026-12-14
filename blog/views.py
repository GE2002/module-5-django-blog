from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import CommentForm, PostForm
from .models import Comment, Post


def post_list(request):
    posts = Post.objects.filter(
        published_date__lte=timezone.now()
    ).order_by("published_date")
    return render(request, "blog/post_list.html", {"posts": posts})


def post_detail(request, pk):
    posts = Post.objects.all()
    if not request.user.is_authenticated:
        posts = posts.filter(published_date__lte=timezone.now())

    post = get_object_or_404(posts, pk=pk)
    return render(request, "blog/post_detail.html", {"post": post})


@login_required(login_url="login")
def post_new(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect("post_detail", pk=post.pk)
    else:
        form = PostForm()

    return render(request, "blog/post_edit.html", {"form": form})


@login_required(login_url="login")
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect("post_detail", pk=post.pk)
    else:
        form = PostForm(instance=post)

    return render(request, "blog/post_edit.html", {"form": form, "editing": True})


@login_required(login_url="login")
def post_draft_list(request):
    drafts = Post.objects.filter(published_date__isnull=True).order_by("-created_date")
    return render(request, "blog/post_draft_list.html", {"drafts": drafts})

@login_required(login_url="login")
@require_POST
def post_publish(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.published_date is None:
        post.published_date = timezone.now()
        post.save(update_fields=["published_date"])
    return redirect("post_detail", pk=post.pk)

@login_required(login_url="login")
@require_POST
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    post.delete()
    return redirect("post_list")

def add_comment_to_post(request, pk):
    published_posts = Post.objects.filter(published_date__lte=timezone.now())
    post = get_object_or_404(published_posts, pk=pk)

    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.save()
            return redirect("post_detail", pk=post.pk)
    else:
        form = CommentForm()

    return render(request, "blog/add_comment.html", {"form": form})

@login_required(login_url="login")
@require_POST
def comment_approve(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    comment.approved_comment = True
    comment.save(update_fields=["approved_comment"])
    return redirect("post_detail", pk=comment.post_id)


@login_required(login_url="login")
@require_POST
def comment_remove(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    post_id = comment.post_id
    comment.delete()
    return redirect("post_detail", pk=post_id)