"""CBV для приложения order."""

from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Count, Q

from courier.models import Courier
from order.models import Order
from order.forms import OrderForm
from homepage.mixins import DataMixin


class OrderListView(DataMixin, ListView):
    model = Order
    template_name = 'order/order_list.html'
    context_object_name = 'orders'
    title = 'Заказы'

    def get_queryset(self):
        queryset = Order.objects.select_related('courier', 'user')
        
        status = self.request.GET.get("status", "").strip()
        if status:
            queryset = queryset.filter(status=status)

        search = self.request.GET.get("search", "").strip()
        if search:
            queryset = queryset.filter(Q(number__icontains=search) | Q(address__icontains=search))

        courier_id = self.request.GET.get("courier", "").strip()
        if courier_id.isdigit():
            queryset = queryset.filter(courier_id=int(courier_id))

        sort = self.request.GET.get("sort", "date")
        sort_fields = {"date": "-date", "weight": "-weight", "cost": "-cost"}
        sort_field = sort_fields.get(sort, "-date")

        return queryset.order_by(sort_field, "id")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['couriers'] = Courier.objects.all()
        context['status'] = self.request.GET.get("status", "")
        context['search'] = self.request.GET.get("search", "")
        context['courier_id'] = self.request.GET.get("courier", "")
        context['sort'] = self.request.GET.get("sort", "date")
        return context


class OrderDetailView(DataMixin, DetailView):
    model = Order
    template_name = 'order/order_detail.html'
    context_object_name = 'order'
    pk_url_kwarg = 'order_id'
    
    def get_queryset(self):
        return Order.objects.select_related('courier', 'user')


class OrderCreateView(DataMixin, CreateView):
    model = Order
    form_class = OrderForm
    template_name = 'order/order_form.html'
    success_url = reverse_lazy('order:orders')
    title = 'Создать заказ'

    def form_valid(self, form):
        # Назначаем владельца (по методичке)
        from users.models import User
        user = User.objects.first() # Для демо берем первого
        if user:
            form.instance.user = user
        return super().form_valid(form)


class OrderUpdateView(DataMixin, UpdateView):
    model = Order
    form_class = OrderForm
    template_name = 'order/order_form.html'
    pk_url_kwarg = 'order_id'
    title = 'Редактировать заказ'

    def get_success_url(self):
        return reverse_lazy('order:order_detail', kwargs={'order_id': self.object.pk})


class OrderDeleteView(DataMixin, DeleteView):
    model = Order
    template_name = 'order/order_confirm_delete.html'
    pk_url_kwarg = 'order_id'
    success_url = reverse_lazy('order:orders')


class OrderStatisticsView(DataMixin, ListView):
    model = Courier
    template_name = 'order/order_statistics.html'
    context_object_name = 'stats'
    title = 'Статистика'

    def get_queryset(self):
        return Courier.objects.annotate(
            total_orders=Count("orders"),
            active_orders=Count("orders", filter=Q(orders__status="в пути"))
        ).order_by("-total_orders")