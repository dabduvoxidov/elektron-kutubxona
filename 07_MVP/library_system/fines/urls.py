from django.urls import path
from . import views

urlpatterns = [
    path("fines/", views.FineList.as_view(), name="fine_list"),
    path("fines/<int:pk>/pay/", views.FinePay.as_view(), name="fine_pay"),
]
