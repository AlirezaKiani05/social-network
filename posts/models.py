from django.db import models
from django.conf import settings


class Post(models.Model):
    user = models.ForeignKey(
        to=settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    title = models.CharField(max_length=20)
    caption = models.TextField(max_length=50)
    is_active = models.BooleanField(default=True)
    is_public = models.BooleanField(default=True)
    created_time = models.DateTimeField(auto_now_add=True)
    updated_time = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Posts'
        verbose_name_plural = 'Posts'

    def __str__(self):
        return self.title


class PostFile(models.Model):
    post = models.ForeignKey(to=Post, on_delete=models.CASCADE)
    file = models.FileField()
    created_time = models.DateTimeField(auto_now_add=True)
    updated_time = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'PostFile'
        verbose_name_plural = 'PostFiles'

    def __str__(self):
        return self.post.title


class Comment(models.Model):
    post = models.ForeignKey(to=Post, on_delete=models.CASCADE,related_name='comments')
    user = models.ForeignKey(
        to=settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    text = models.CharField(max_length=25)
    is_approved = models.BooleanField(default=False)
    created_time = models.DateTimeField(auto_now_add=True)
    updated_time = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Comment'
        verbose_name_plural = 'Comments'


class Like(models.Model):
    post=models.ForeignKey(to=Post,on_delete=models.CASCADE,related_name='likes')
    user=models.ForeignKey(to=settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    is_liked=models.BooleanField(default=True)
    created_time=models.DateTimeField(auto_now_add=True)
    updated_time=models.DateTimeField(auto_now=True)
    class Meta:
        verbose_name='like'
        verbose_name_plural='likes'
    
    
class ReplyCommentModel (models.Model): 
    comment=models.ForeignKey(to='Comment',on_delete=models.CASCADE,related_name='replies')
    user=models.ForeignKey(to=settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    text = models.CharField(max_length=25)
    is_approved = models.BooleanField(default=False)
    created_time = models.DateTimeField(auto_now_add=True)
    updated_time = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = ("reply comment")
        verbose_name_plural = ("reply comments")

