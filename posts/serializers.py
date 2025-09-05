from rest_framework import serializers

from .models import Post,PostFile, Comment, Like, ReplyCommentModel


class PostSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    post_files = serializers.SerializerMethodField(read_only=True)

    files =serializers.ListField(
        child=serializers.FileField(),
        write_only=True,
        required=False
                                 )
    
    class Meta:
        model = Post
        fields = ('user', 'title', 'caption','files','post_files' ,'is_active', 'is_public')
    def create(self,validated_data):
        files_data = validated_data.pop('files',[])
        post=Post.objects.create(**validated_data)
        for file in files_data:                        
            PostFile.objects.create(post=post, file=file)  
        return post 
    
    def get_post_files(self, obj):
        return [file.file.url for file in obj.postfile_set.all()]
            
        
class CommentSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField()
    # post=PostSerializer()

    class Meta:
        model = Comment
        fields = ('post', 'user', 'text')
        extra_kwargs = {
            'user': {'read_only': True},
            'post': {'read_only': True}
        }


class LikeSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField()
    # post=PostSerializer()

    class Meta:
        model = Like
        fields = ('post', 'user', 'is_liked')
        extra_kwargs = {
            'user': {'read_only': True},
            'post': {'read_only': True},
            'is_liked': {'required': False}
        }


class ReplyCommentSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    post=PostSerializer(read_only=True)
    comment=CommentSerializer(read_only=True)

    class Meta:
        model = ReplyCommentModel
        fields = ('post','comment', 'user', 'text')
    def get_comment(self, obj):
       return obj.comment.text    
