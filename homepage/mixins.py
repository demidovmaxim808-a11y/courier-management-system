"""Примеси для классовых представлений."""


class DataMixin:
    """Добавляет заголовок страницы и настройки пагинации в контекст."""
    title = None
    paginate_by = 5

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.title:
            context['title'] = self.title
        return context