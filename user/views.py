from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView, UpdateView

from media.models import Movie, Series, Anime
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


class UserProfileView(LoginRequiredMixin,TemplateView):
    template_name = 'profile.html'
    extra_context = {'title': 'Profile'}

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        movies = list(Movie.objects.filter(favorite=self.request.user))
        series = list(Series.objects.filter(favorite=self.request.user))
        anime = list(Anime.objects.filter(favorite=self.request.user))
        current_type = self.request.GET.get('type','all')
        current_sort = self.request.GET.get('sort', 'title')
        context["current_type"] = current_type
        context["current_sort"] = current_sort

        if current_type == 'movies':
            items = movies
        elif current_type == 'series':
            items = series
        elif current_type == 'anime':
            items = anime
        else:
            items = movies + series + anime

        if current_sort == 'title':
            items = sorted(items, key=lambda obj: obj.title)
        elif current_sort == 'year':
            items = sorted(items, key=lambda obj: obj.year)
        elif current_sort == '-year':
            items = sorted(items, key=lambda obj: obj.year, reverse=True)
        elif current_sort == '-added':
            items = sorted(items, key=lambda obj: obj.added,reverse=True)



        context["items"] = items
        return context


class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    form_class = ProfileUpdateAvatarForm
    success_url = reverse_lazy ('user:profile')
    http_method_names = ['post']

    def get_object(self, *args, **kwargs):
        return self.request.user






