from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView, UpdateView

from user.forms import CustomUserCreationForm, ProfileUpdateAvatarForm
from user.models import User

user_model = get_user_model()


class RegisterPageView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'registration.html'
    success_url = reverse_lazy ('user:login')
    extra_context = {'title': 'Register'}

class LoginPageView(LoginView):
    template_name = 'login.html'
    next_page = reverse_lazy ('main:main')
    extra_context = {'title': 'Login'}

class LogoutPageView(LogoutView):
    next_page = reverse_lazy ('main:main')
    extra_context = {'title': 'Logout'}


class UserProfileView(TemplateView):
    form_class = User
    template_name = 'profile.html'
    success_url = reverse_lazy ('user:profile')
    extra_context = {'title': 'Profile'}

class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    form_class = ProfileUpdateAvatarForm
    success_url = reverse_lazy ('user:profile')
    http_method_names = ['post']

    def get_object(self, *args, **kwargs):
        return self.request.user






