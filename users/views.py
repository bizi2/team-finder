from django.contrib.auth import get_user_model, login, logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_GET

from skills.models import Skill
from .forms import ChangePasswordForm, EditProfileForm, LoginForm, RegisterForm

User = get_user_model()


def register_view(request):
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("login")
    return render(request, "users/register.html", {"form": form})


def login_view(request):
    form = LoginForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.user)
        return redirect("projects:project_list")
    return render(request, "users/login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("projects:project_list")


@require_GET
def user_detail(request, pk):
    user = get_object_or_404(User.objects.prefetch_related("skills"), pk=pk)
    return render(request, "users/user-details.html", {"user": user})


@login_required
def edit_profile(request, pk):
    if request.user.pk != pk:
        return redirect("users:user_detail", pk=pk)
    form = EditProfileForm(
        request.POST or None,
        request.FILES or None,
        instance=request.user,
    )
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("users:user_detail", pk=pk)
    return render(request, "users/edit_profile.html", {"form": form})


@login_required
def change_password(request):
    form = ChangePasswordForm(request.user, request.POST or None)
    if request.method == "POST" and form.is_valid():
        request.user.set_password(form.cleaned_data["new_password1"])
        request.user.save()
        return redirect("user_detail", pk=request.user.pk)
    return render(request, "users/change_password.html", {"form": form})


@require_GET
def user_list(request):
    qs = User.objects.prefetch_related("skills").order_by("id")
    all_skills = Skill.objects.all()
    active_skill = request.GET.get("skill")

    if active_skill:
        qs = qs.filter(skills__name=active_skill).distinct()

    page = Paginator(qs, 12).get_page(request.GET.get("page"))
    return render(request, "users/participants.html", {
        "participants": page,
        "all_skills": all_skills,
        "active_skill": active_skill,
    })