from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_GET, require_POST

from .models import Skill

User = get_user_model()


@require_GET
def skill_autocomplete(request):
    q = request.GET.get("q", "").strip()
    qs = Skill.objects.filter(name__istartswith=q).order_by("name").values("id", "name")[:10]
    return JsonResponse(list(qs), safe=False)


@login_required
@require_POST
def user_skill_add(request, pk):
    user = get_object_or_404(User, pk=pk)
    if user.pk != request.user.pk:
        return JsonResponse({"status": "error"}, status=403)

    skill_id = request.POST.get("skill_id")
    name = request.POST.get("name", "").strip()
    created = False

    if skill_id:
        skill = get_object_or_404(Skill, pk=skill_id)
    elif name:
        skill, created = Skill.objects.get_or_create(name=name)
    else:
        return JsonResponse({"status": "error", "detail": "skill_id or name required"}, status=400)

    if user.skills.filter(pk=skill.pk).exists():
        return JsonResponse({"skill_id": skill.pk, "created": created, "added": False})

    user.skills.add(skill)
    return JsonResponse({"skill_id": skill.pk, "created": created, "added": True})


@login_required
@require_POST
def user_skill_remove(request, pk, skill_id):
    user = get_object_or_404(User, pk=pk)
    if user.pk != request.user.pk:
        return JsonResponse({"status": "error"}, status=403)
    skill = get_object_or_404(Skill, pk=skill_id)
    if not user.skills.filter(pk=skill.pk).exists():
        return JsonResponse({"status": "error", "detail": "not linked"}, status=400)
    user.skills.remove(skill)
    return JsonResponse({"status": "ok"})