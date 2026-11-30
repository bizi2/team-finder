from django.urls import path
from skills import views as skill_views
from . import views

app_name = "users"

urlpatterns = [
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("change-password/", views.change_password, name="change_password"),
    path("list/", views.user_list, name="user_list"),
    path("skills/", skill_views.skill_autocomplete, name="user_skill_autocomplete"),
    path("<int:pk>/", views.user_detail, name="user_detail"),
    path("<int:pk>/edit/", views.edit_profile, name="edit_profile"),
    path("<int:pk>/skills/add", skill_views.user_skill_add, name="user_skill_add"),
    path("<int:pk>/skills/<int:skill_id>/remove/", skill_views.user_skill_remove, name="user_skill_remove"),
]