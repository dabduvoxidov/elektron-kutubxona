from django.urls import path
from . import views

urlpatterns = [
    path("loans/", views.LoanList.as_view(), name="loan_list"),
    path("loans/new/", views.LoanCreate.as_view(), name="loan_create"),
    path("loans/<int:pk>/edit/", views.LoanUpdate.as_view(), name="loan_update"),
    path("loans/<int:pk>/delete/", views.LoanDelete.as_view(), name="loan_delete"),
    path("loans/<int:pk>/return/", views.LoanReturn.as_view(), name="loan_return"),
    path("rent/<int:copy_id>/", views.RentSelf.as_view(), name="rent_self"),
]
