

from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Article, Category


def home(request):

    query = request.GET.get("q", "").strip()
    selected_category = request.GET.get("category", "")

    articles = Article.objects.filter(
        status=Article.Status.PUBLISHED
    ).select_related(
        "category", "author"
    ).order_by("-published_at")

    if query:
        articles = articles.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query)
        )

    if selected_category:
        articles = articles.filter(
            category__slug=selected_category
        )

    categories = Category.objects.all().order_by("name")

    context = {
        "articles": articles,
        "categories": categories,
        "query": query,
        "selected_category": selected_category
    }

    return render(request, "news/home.html", context)


def article_detail(request, slug):

    article = get_object_or_404(
        Article.objects.select_related("category", "author"),
        slug=slug,
        status=Article.Status.PUBLISHED
    )

    context = {
        "article": article
    }

    return render(request, "news/article_detail.html", context)
