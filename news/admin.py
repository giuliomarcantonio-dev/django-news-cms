
from django.contrib import admin
from django.utils import timezone
from .models import Category, Article


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "author",
        "status",
        "created_at",
        "published_at"
    )

    list_filter = (
        "status",
        "category",
        "created_at"
    )

    search_fields = ("title", "content")

    prepopulated_fields = {"slug": ("title",)}

    readonly_fields = (
        "created_at",
        "updated_at",
        "published_at"
    )

    ordering = ("-created_at",)

    def save_model(self, request, obj, form, change):
        if obj.status == Article.Status.PUBLISHED:
            if obj.published_at is None:
                obj.published_at = timezone.now()
        else:
            obj.published_at = None

        super().save_model(request, obj, form, change)


admin.site.site_header = "NewsHub CMS Administration"
admin.site.site_title = "NewsHub CMS"
admin.site.index_title = "Content Management Dashboard"
