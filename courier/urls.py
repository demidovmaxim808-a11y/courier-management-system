from django.urls import path
from . import views

app_name = "courier"

urlpatterns = [
    path("", views.CourierListView.as_view(), name="couriers"),
    path("create/", views.CourierCreateView.as_view(), name="courier_create"),
    path("<int:courier_id>/", views.CourierDetailView.as_view(), name="courier_detail"),
    path("<int:courier_id>/edit/", views.CourierUpdateView.as_view(), name="courier_edit"),
]