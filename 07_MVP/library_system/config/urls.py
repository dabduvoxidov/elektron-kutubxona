from django.contrib import admin
from django.contrib.auth import views as auth
from django.urls import include, path

from . import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("login/", auth.LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", auth.LogoutView.as_view(), name="logout"),
    path("dashboard/", views.Dashboard.as_view(), name="dashboard"),
    path("cabinet/", views.cabinet, name="cabinet"),
    path("books/", include("books.urls")),
    path("members/", include("members.urls")),
    path("", include("copies.urls")),
    path("", include("loans.urls")),
    path("", include("fines.urls")),
]
