from django.core.paginator import Paginator
from django.views.generic import TemplateView

from media.models import Movie, Anime, Series


class SearchView(TemplateView):
    template_name = "search.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["query"] = self.request.GET.get("q", "").strip()

        movies = list(Movie.objects.filter(title__icontains=context["query"]))
        series = list(Series.objects.filter(title__icontains=context["query"]))
        anime = list(Anime.objects.filter(title__icontains=context["query"]))
        all_media = movies + series + anime

        paginator = Paginator(all_media, 5)
        page_number = self.request.GET.get("page")
        page_obj = paginator.get_page(page_number)
        context["page_obj"] = page_obj
        return context


