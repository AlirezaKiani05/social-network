from django.urls import path

from .views import PostView,PostListView,CommentView,LikeView,ReplyCommentView

urlpatterns = [
    path('post/',PostView.as_view(),name='post'),
    path('post/<int:post_pk>/',PostView.as_view(),name='post-detail'),
    path('posts-list/',PostListView.as_view(),name='posts-list'),
    path('post/<int:post_pk>/comments/',CommentView.as_view(),name='comments'),
    path('post/<int:post_pk>/likes/',LikeView.as_view(),name='likes'),
    path('post/comments/<int:comment_pk>/reply-comments/',ReplyCommentView.as_view(),name='reply-comments')
   

]
