from django.http import Http404
from django.views.generic import DetailView, ListView

from media.models import Anime, Movie, Series


class MediaListView(ListView):
    template_name = "media_list.html"
    context_object_name = "media_list"
    title = ""

    paginate_by = 2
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


    def get_object(self, queryset=None):
        slug = self.kwargs.get("slug")

        for model in [Anime, Movie, Series]:
            obj = model.objects.filter(slug=slug).first()
            if obj:
                return obj
        raise Http404("media not found.")









