from django.urls import path
from . import views

urlpatterns = [
    path("books/<int:book_pk>/copies/new/", views.CopyCreate.as_view(), name="copy_create"),
    path("copies/<int:pk>/edit/", views.CopyUpdate.as_view(), name="copy_update"),
    path("copies/<int:pk>/delete/", views.CopyDelete.as_view(), name="copy_delete"),
]
