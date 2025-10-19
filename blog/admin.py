from django.contrib import admin

# Register your models here.

from .models import Post, Comment


# декоратор
# Это нужно, чтобы изменять поведение функции (метода), не внося изменение в сам код функции
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ["title", "slug", "author", "body", "publish"]
    # list_filter = ["status", "publish", "author"]
    # prepopulated_fields = {"slug": ("title",)}
    # raw_id_fields = ["author"]
    # date_hierarchy = "publish"
    # ordering = ["status", "publish"]
    show_facets = admin.ShowFacets.ALWAYS


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ["post", "name", "email", "body", "created", "updated", "active"]
    show_facets = admin.ShowFacets.ALWAYS
