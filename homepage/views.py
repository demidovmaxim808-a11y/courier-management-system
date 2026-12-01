from django.views.generic import TemplateView
from django.shortcuts import render
from homepage.mixins import DataMixin


class HomeView(DataMixin, TemplateView):
    template_name = 'homepage/index.html'
    title = 'Главная'


def page_not_found(request, exception):
    """Обработчик ошибки 404 (остается функцией)."""
    return render(request, '404.html', status=404)