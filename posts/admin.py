from django.contrib import admin
from .models import Post, PostFile,Like,Comment,ReplyCommentModel


class PostFileInlineAdmin(admin.TabularInline):
    model=PostFile
    fields = ('file',)
    extra=0


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['id','user','title', 'is_active', 'created_time']
    inlines = [PostFileInlineAdmin]
    
@admin.register(Like)    
class LikeAdmin(admin.ModelAdmin):
    list_display = ('post', 'user', 'is_liked')
    list_filter = ('is_liked',)
    date_hierarchy = 'created_time' 
    
    
class ReplyCommentAdmin(admin.TabularInline):  
    model=ReplyCommentModel
    fields=('text',)
    extra=0
     
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id','post' ,'user', 'is_approved')
    list_filter = ('is_approved',)
    date_hierarchy = 'created_time'
    inlines=[ReplyCommentAdmin]


    
    



    

    
