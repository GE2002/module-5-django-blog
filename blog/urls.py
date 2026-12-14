from django.urls import include, path
from django.contrib.auth import views as auth_views

from . import views

urlpatterns = [
    path("", views.post_list, name="post_list"),
    path("post/<int:pk>/", views.post_detail, name="post_detail"),
    path("post/new/", views.post_new, name="post_new"),
    path("post/<int:pk>/edit/", views.post_edit, name="post_edit"),
    path("drafts/", views.post_draft_list, name="post_draft_list"),
    path("post/<int:pk>/publish/", views.post_publish, name="post_publish"),
    path("post/<int:pk>/delete/", views.post_delete, name="post_delete"),
    path("accounts/login/", auth_views.LoginView.as_view(template_name="blog/login.html", next_page="post_list"), name="login"),
    path("accounts/logout/", auth_views.LogoutView.as_view(next_page="post_list"), name="logout"),
    path("post/<int:pk>/comment/", views.add_comment_to_post, name="add_comment_to_post"),
    path("comment/<int:pk>/approve/", views.comment_approve, name="comment_approve"),
    path("comment/<int:pk>/remove/", views.comment_remove, name="comment_remove"),
]