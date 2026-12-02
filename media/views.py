from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import Http404
from django.shortcuts import redirect
from django.views import View
from django.views.generic import DetailView, ListView

from media.models import Anime, Movie, Series


def get_media_by_slug(slug):
    for model in [Anime, Movie, Series]:
        obj = model.objects.filter(slug=slug).first()
        if obj:
            return obj
    raise Http404("media not found.")


class MediaListView(ListView):
    template_name = "media_list.html"
    context_object_name = "media_list"
    title = ""

    paginate_by = 10
    ordering = "title"

    def get_context_data(self,**kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = self.title
        return context


class MoviesListView(MediaListView):
    model = Movie
    title = "Movie"

class AnimeListView(MediaListView):
    model = Anime
    title = "Anime"

class SeriesListView(MediaListView):
    model = Series
    title = "Series"

class MediaDetailsView(DetailView):
    template_name = "media_details.html"
    context_object_name = "media"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        if user.is_authenticated:
            context["in_collection"] = self.object.favorite.filter(pk=user.pk).exists()
        else:
            context["in_collection"] = False
        return context



    def get_object(self, queryset=None):
        media = get_media_by_slug(self.kwargs["slug"])
        return media


class ToggleFavoriteView(LoginRequiredMixin,View):

    def post(self,request,slug):
        media = get_media_by_slug(slug)
        user = request.user
        if media.favorite.filter(pk=user.pk).exists():
            media.favorite.remove(user.pk)
        else:
            media.favorite.add(user.pk)
        return redirect("media:media_details",slug=slug)


