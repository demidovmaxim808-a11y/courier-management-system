from django.urls import path
from . import views

app_name = "order"

urlpatterns = [
    path("", views.OrderListView.as_view(), name="orders"),
    path("statistics/", views.OrderStatisticsView.as_view(), name="order_statistics"),
    path("create/", views.OrderCreateView.as_view(), name="order_create"),
    path("<int:order_id>/", views.OrderDetailView.as_view(), name="order_detail"),
    path("<int:order_id>/edit/", views.OrderUpdateView.as_view(), name="order_edit"),
    path("<int:order_id>/delete/", views.OrderDeleteView.as_view(), name="order_delete"),
]