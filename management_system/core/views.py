from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from customers.models import Customer
from employees.models import Employee


class HomeView(TemplateView):
    """Home page view - redirect to login if not authenticated."""
    template_name = 'core/home.html'


class DashboardView(LoginRequiredMixin, TemplateView):
    """Dashboard showing system statistics."""
    template_name = 'core/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_customers'] = Customer.objects.count()
        context['total_employees'] = Employee.objects.count()
        context['recent_customers'] = Customer.objects.all()[:5]
        context['employees'] = Employee.objects.all()
        return context
