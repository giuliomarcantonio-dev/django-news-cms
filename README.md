
# NewsHub CMS

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2_LTS-092E20?style=for-the-badge&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-8_Passed-brightgreen?style=for-the-badge)

## Overview

NewsHub CMS is a web-based Content Management System
developed using Python and Django.

The application provides a responsive public news
website and an administration panel for managing
articles, categories, users and multimedia content.

This personal project was developed to strengthen
my practical skills in backend development,
relational databases, software architecture and
Content Management Systems.

## Screenshots

### Homepage

![Homepage](screenshots/homepage.png)

### Article Detail

![Article Detail](screenshots/article-detail.png)

### Administration Dashboard

![Administration](screenshots/admin-dashboard.png)

### Search and Category Filtering

![Search](screenshots/search-filter.png)

## Features

### Public Website

- Responsive news homepage.
- Article detail pages.
- Article cover images.
- Category filtering.
- Full-text search across titles and content.
- Publication date and author information.
- Visibility restricted to published articles.

### Content Management

- Django administration panel.
- Administrator authentication.
- Article CRUD operations.
- Category management.
- Draft and published article states.
- Automatic publication timestamps through the admin.
- Automatic slug suggestions.
- Image upload management.
- User and permission management.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Django | Backend web framework |
| SQLite | Relational database |
| Django ORM | Database interaction |
| HTML5 | Template structure |
| CSS3 | Custom styling |
| Bootstrap | Responsive user interface |
| Pillow | Image handling |
| python-dotenv | Environment configuration |
| Git | Version control |

## Software Architecture

The project follows Django's Model-View-Template
(MVT) architecture.

```mermaid
flowchart TD
    A[Browser] --> B[URL Dispatcher]
    B --> C[Views]
    C <--> D[Models and ORM]
    D <--> E[(SQLite Database)]
    C --> F[HTML Templates]
    F --> G[HTTP Response]
    G --> A
```

## Database Design

```mermaid
erDiagram
    USER ||--o{ ARTICLE : writes
    CATEGORY ||--o{ ARTICLE : contains

    USER {
        int id PK
        string username
        string email
    }

    CATEGORY {
        int id PK
        string name
        string slug
        text description
    }

    ARTICLE {
        int id PK
        string title
        string slug
        text content
        string image
        int author_id FK
        int category_id FK
        string status
        datetime created_at
        datetime updated_at
        datetime published_at
    }
```

## Project Structure

```text
django-news-cms/
    config/
        settings.py
        urls.py
        asgi.py
        wsgi.py
    news/
        migrations/
        static/
        templates/
        admin.py
        apps.py
        models.py
        views.py
        urls.py
        tests.py
    screenshots/
    .env.example
    .gitignore
    manage.py
    requirements.txt
    README.md
```

## Local Installation

### 1. Clone the repository

```bash
git clone https://github.com/giuliomarcantonio-dev/django-news-cms.git
cd django-news-cms
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows using Git Bash:

```bash
source .venv/Scripts/activate
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Generate a unique Django secret key:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Replace the placeholder in the local `.env` file
with the generated key.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create an administrator

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

Public website:

http://127.0.0.1:8000/

Administration panel:

http://127.0.0.1:8000/admin/

Create categories and articles through the
administration panel to populate the website.

## Automated Testing

The project includes eight automated integration tests.

```bash
python manage.py test
```

| Test | Result |
|---|---|
| Homepage HTTP response | Passed |
| Published article visibility | Passed |
| Draft article visibility | Passed |
| Article detail page | Passed |
| Draft article access protection | Passed |
| Article search | Passed |
| Category filtering | Passed |
| Combined search and filtering | Passed |

## Security Practices

- Environment-based secret key configuration.
- Django authentication and password hashing.
- Administrative access control.
- Public access restricted to published articles.
- Exclusion of local credentials and databases from Git.
- ORM-based database queries.
- Built-in Django security mechanisms.

This application is configured for local development.
Production deployment requires additional configuration.

## Learning Objectives

- Django MVT architecture.
- Object-oriented programming.
- Relational database modeling.
- ORM and QuerySet operations.
- HTTP requests and URL routing.
- Template inheritance.
- CRUD operations.
- Authentication and authorization.
- Automated software testing.
- Git and GitHub version control.

## Future Improvements

- Article pagination.
- Rich text editor.
- Public user registration.
- Article comments.
- REST API.
- PostgreSQL integration.
- Docker containerization.
- Production deployment.

## Author

**Giulio Marcantonio**

Computer Science Graduate - University of L'Aquila

[LinkedIn](https://www.linkedin.com/in/giulio-marcantonio-880329212/)

[GitHub](https://github.com/giuliomarcantonio-dev)
