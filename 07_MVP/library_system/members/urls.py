from django.urls import path
from . import views

urlpatterns = [
    path("", views.MemberList.as_view(), name="member_list"),
    path("new/", views.MemberCreate.as_view(), name="member_create"),
    path("<int:pk>/edit/", views.MemberUpdate.as_view(), name="member_update"),
    path("<int:pk>/delete/", views.MemberDelete.as_view(), name="member_delete"),
]
