# Pulse — demo social network

**Pulse** is a small-but-realistic Django + Django REST Framework codebase that mixes
**Twitter-style microblogging** (posts, reposts, follows, hashtags, mentions) with
**Facebook-style social features** (rich profiles, friendships, reactions, direct
messages, notifications).

It is intentionally built as a *structurally rich* codebase: many Django apps with
cross-app relationships, both server-rendered HTML views **and** a DRF JSON API,
shared abstract model bases, view/serializer mixins, and template-rendering views —
the kind of architecture that benefits from generated, always-current docs.

## Apps

| App | Responsibility |
|-----|----------------|
| `core` | Shared abstract models (`TimeStampedModel`, `UUIDModel`, `SoftDeleteModel`), view/serializer mixins, base serializer, permissions, pagination. |
| `accounts` | Custom `User` model, registration / login / logout, user API. |
| `profiles` | Public profiles, profile links, badges. |
| `posts` | Posts (statuses + tweets), reposts, hashtags, mentions, media, polls. |
| `social` | The social graph: directional follows + bidirectional friendships, blocks. |
| `engagement` | Comments (threaded), reactions, likes, bookmarks. |
| `feed` | Home timeline + explore; fan-out services that stitch posts × social × engagement. |
| `notifications` | Activity notifications + per-user preferences; signal-driven. |
| `messaging` | Direct-message conversations, participants, messages. |

## Layout

```
config/        settings, urls, wsgi/asgi
core/          shared bases + mixins
<app>/
  models.py        ORM models (mostly extend core.TimeStampedModel)
  serializers.py   DRF serializers (extend core.BaseModelSerializer)
  views.py         server-rendered HTML views (template_name / render)
  api.py           DRF viewsets / APIViews
  urls.py          HTML routes
  api_urls.py      JSON API routes (DRF router)
  templates/<app>/ HTML templates
```

## Running it

```bash
python -m venv .venv && . .venv/bin/activate   # (Windows: .venv\Scripts\activate)
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

> Migrations are not checked in (kept out to avoid auto-generated noise); run
> `makemigrations` once before `migrate`.

## Using it as a Doc Maker fixture

Point a project's `local_path` at this directory and index it — the Django L2
analyzer will extract models, views, serializers, routes, templates, and the
`imports` / `inherits` / `renders` edges between apps.
