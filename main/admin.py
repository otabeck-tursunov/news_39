from django.contrib import admin
from django.utils.html import format_html

from .models import *


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)


class ContentInline(admin.StackedInline):
    model = Content
    extra = 1


class CommentInline(admin.StackedInline):
    model = Comment
    extra = 0


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'cover_preview', 'author', 'read_time', 'views', 'published', 'important', 'created_at',
                    'category',)
    list_filter = ('category', 'published', 'author')
    search_fields = ('title', 'intro')
    inlines = [ContentInline]

    def cover_preview(self, obj):
        if obj.cover:
            return format_html(
                '<img src="{}" width="176" height="100" style="object-fit: cover;" />',
                obj.cover.url
            )
        return "No cover"


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'text', 'created_at', 'article',)
    list_filter = ('article', 'email',)


admin.site.register(
    [
        Moment,
        Contact,
        Newsletter
    ]
)
