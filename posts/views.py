from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from utils import get_post, get_comment

from .models import Post, Like, Comment,ReplyCommentModel
from .serializers import PostSerializer, LikeSerializer, CommentSerializer, ReplyCommentSerializer


class PostView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = PostSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request, post_pk):
        try:
            post = Post.objects.get(pk=post_pk, user=request.user)
        except Post.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = PostSerializer(post)
        return Response(serializer.data, status=status.HTTP_200_OK)


class PostListView(APIView):
    def get(self, request):
        posts = Post.objects.filter(is_active=True)
        serializer = PostSerializer(posts, many=True)
        return Response(serializer.data)


class LikeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, post_pk):
        post = get_post(post_pk)
        if not post:
            return Response(status=status.HTTP_404_NOT_FOUND)
        likes = Like.objects.filter(is_liked=True, post=post).count()
        return Response({"likes": likes})

    def post(self, request, post_pk):
        post = get_post(post_pk)
        if not post:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = LikeSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save(post=post, user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CommentView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, post_pk):
        post = get_post(post_pk)
        if not post:
            return Response(status=status.HTTP_404_NOT_FOUND)
        comments = Comment.objects.filter(is_approved=True, post=post)
        serializer = CommentSerializer(comments, many=True)
        return Response(serializer.data)

    def post(self, request, post_pk):
        post = get_post(post_pk)
        if not post:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = CommentSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save(post=post, user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(status=status.HTTP_400_BAD_REQUEST)


class ReplyCommentView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, comment_pk):
        comment = get_comment(comment_pk) 
        if not comment:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = ReplyCommentSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save(comment=comment, user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(status=status.HTTP_400_BAD_REQUEST)
    
    
    def get(self,request,comment_pk):
        comment=get_comment(comment_pk)
        if not comment:
            return Response(status=status.HTTP_404_NOT_FOUND)
        reply_comments=ReplyCommentModel.objects.filter(is_approved=True,comment=comment)
        serializer=ReplyCommentSerializer(reply_comments,many=True)
        return Response(serializer.data)
        
    
