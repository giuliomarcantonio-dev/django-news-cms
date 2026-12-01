
from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.utils import timezone

from .models import Article, Category


class NewsTests(TestCase):

    def setUp(self):

        self.user = get_user_model().objects.create_user(
            username="testuser",
            password="test-password-123"
        )

        self.technology = Category.objects.create(
            name="Technology",
            slug="technology"
        )

        self.sport = Category.objects.create(
            name="Sport",
            slug="sport"
        )

        self.article = Article.objects.create(
            title="Getting Started with Django",
            slug="getting-started-with-django",
            content="Learn Python web development.",
            category=self.technology,
            author=self.user,
            status=Article.Status.PUBLISHED,
            published_at=timezone.now()
        )

        self.draft = Article.objects.create(
            title="Draft Article",
            slug="draft-article",
            content="This article is not published.",
            category=self.technology,
            author=self.user,
            status=Article.Status.DRAFT
        )

        self.sport_article = Article.objects.create(
            title="Chess Championship",
            slug="chess-championship",
            content="Competitive chess news.",
            category=self.sport,
            author=self.user,
            status=Article.Status.PUBLISHED,
            published_at=timezone.now()
        )

    def test_homepage_status(self):

        response = self.client.get(
            reverse("news:home")
        )

        self.assertEqual(response.status_code, 200)

    def test_published_articles_visible(self):

        response = self.client.get(
            reverse("news:home")
        )

        self.assertContains(
            response, self.article.title
        )

    def test_draft_articles_hidden(self):

        response = self.client.get(
            reverse("news:home")
        )

        self.assertNotContains(
            response, self.draft.title
        )

    def test_article_detail(self):

        response = self.client.get(
            reverse(
                "news:article_detail",
                args=[self.article.slug]
            )
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.article.content)

    def test_draft_article_returns_404(self):

        response = self.client.get(
            reverse(
                "news:article_detail",
                args=[self.draft.slug]
            )
        )

        self.assertEqual(response.status_code, 404)

    def test_article_search(self):

        response = self.client.get(
            reverse("news:home"),
            {"q": "Django"}
        )

        self.assertContains(response, self.article.title)
        self.assertNotContains(response, self.sport_article.title)

    def test_category_filter(self):

        response = self.client.get(
            reverse("news:home"),
            {"category": "sport"}
        )

        self.assertContains(response, self.sport_article.title)
        self.assertNotContains(response, self.article.title)

    def test_search_and_category_filter(self):

        response = self.client.get(
            reverse("news:home"),
            {"q": "Django", "category": "sport"}
        )

        self.assertNotContains(response, self.article.title)
        self.assertNotContains(response, self.sport_article.title)
        self.assertContains(response, "No articles found.")
