from posts.models import Post,Comment
from rest_framework.response import Response
from rest_framework import status


def get_post(post_pk):
      try:
         return Post.objects.get(pk=post_pk)
      except Post.DoesNotExist:
         return False
      
def get_comment(comment_pk) :
   try:
      return Comment.objects.get(pk=comment_pk)
   except Comment.DoesNotExist:
      return False
        
      
      