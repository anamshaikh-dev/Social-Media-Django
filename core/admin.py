from django.contrib import admin
from .models import User, Post, Comment, Follower

admin.site.register(User)



@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('creater', 'content_text', 'date_created')
    search_fields = ('creater__username', 'content_text')
    list_filter = ('date_created',)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('commenter', 'post', 'comment_content', 'comment_time')
    search_fields = ('commenter__username', 'comment_content')
    list_filter = ('comment_time',)


@admin.register(Follower)
class FollowerAdmin(admin.ModelAdmin):
    list_display = ('user',)
    search_fields = ('user__username',)