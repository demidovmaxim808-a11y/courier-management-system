"""CBV для приложения courier."""

from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.urls import reverse_lazy
from django.db.models import Q

from courier.models import Courier
from courier.forms import CourierForm
from homepage.mixins import DataMixin


class CourierListView(DataMixin, ListView):
    model = Courier
    template_name = 'courier/courier_list.html'
    context_object_name = 'couriers'
    title = 'Курьеры'

    def get_queryset(self):
        query = self.request.GET.get('q', '').strip()
        queryset = Courier.objects.all().order_by('name')
        if query:
            queryset = queryset.filter(Q(name__icontains=query) | Q(zone__icontains=query))
        return queryset


class CourierDetailView(DataMixin, DetailView):
    model = Courier
    template_name = 'courier/courier_detail.html'
    context_object_name = 'courier'
    pk_url_kwarg = 'courier_id'


class CourierCreateView(DataMixin, CreateView):
    model = Courier
    form_class = CourierForm
    template_name = 'courier/courier_form.html'
    success_url = reverse_lazy('courier:couriers')
    title = 'Добавить курьера'


class CourierUpdateView(DataMixin, UpdateView):
    model = Courier
    form_class = CourierForm
    template_name = 'courier/courier_form.html'
    pk_url_kwarg = 'courier_id'
    title = 'Редактировать курьера'

    def get_success_url(self):
        return reverse_lazy('courier:courier_detail', kwargs={'courier_id': self.object.pk})