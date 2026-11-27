from django.urls import path
from . import views

urlpatterns = [
    path("", views.BookList.as_view(), name="book_list"),
    path("new/", views.BookCreate.as_view(), name="book_create"),
    path("<int:pk>/", views.BookDetail.as_view(), name="book_detail"),
    path("<int:pk>/edit/", views.BookUpdate.as_view(), name="book_update"),
    path("<int:pk>/delete/", views.BookDelete.as_view(), name="book_delete"),
]
