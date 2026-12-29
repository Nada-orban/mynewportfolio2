import json
import os

from django.core.cache import cache
from django.core.exceptions import ValidationError
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST

from .models import ContactMessage, Project

MAX_MESSAGES_PER_MINUTE = 5


@require_GET
def projects(request):
    """Return rows in the same shape as projectsdata in data.js."""
    rows = {}
    for p in Project.objects.all():
        suffix = "" if p.column == Project.LEFT else "2"
        number = (p.row - 1) * 2 + p.column
        fields = {"id": number, "title": p.title, "body": p.body, "image": p.image,
                  "github": p.github, "code": p.live_url}
        row = rows.setdefault(p.row, {})
        row.update({key + suffix: value for key, value in fields.items()})
        flag_suffix = "1" if p.column == Project.LEFT else "2"
        row.update({tech + flag_suffix: "true" for tech in p.tech if tech in Project.TECH})
    return JsonResponse(list(rows.values()), safe=False)


@csrf_exempt  # public JSON endpoint, uses no cookies
@require_POST
def contact(request):
    if request.content_type != "application/json":
        return JsonResponse({"error": "Send JSON"}, status=415)

    # Behind a proxy REMOTE_ADDR is the proxy, so the host can name the real header.
    header = os.environ.get("CLIENT_IP_HEADER", "REMOTE_ADDR")
    key = f"contact:{request.META.get(header)}"
    cache.add(key, 0, 60)
    if cache.incr(key) > MAX_MESSAGES_PER_MINUTE:
        return JsonResponse({"error": "Too many messages, try again in a minute"}, status=429)

    try:
        data = json.loads(request.body)
        entry = ContactMessage(
            name=str(data.get("firstname", "")).strip(),
            email=str(data.get("email", "")).strip(),
            message=str(data.get("message", "")).strip(),
        )
        entry.full_clean()
    except (ValueError, AttributeError):
        return JsonResponse({"error": "Invalid JSON"}, status=400)
    except ValidationError as error:
        return JsonResponse({"errors": error.message_dict}, status=400)
    entry.save()
    return JsonResponse({"ok": True}, status=201)
