from django.views.generic import CreateView
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.contrib.auth.models import User
from .forms import LoginForm, SignUpForm


class CustomLoginView(LoginView):
    """Custom login view."""
    form_class = LoginForm
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True


class CustomLogoutView(LogoutView):
    """Custom logout view."""
    template_name = 'accounts/logout.html'


class SignUpView(CreateView):
    """User registration view."""
    form_class = SignUpForm
    template_name = 'accounts/signup.html'
    success_url = reverse_lazy('accounts:login')
    model = User
