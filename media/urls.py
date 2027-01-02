from django.urls import path

from media import views

app_name = "media"

urlpatterns = [
    path("movie/", views.MoviesListView.as_view(), name="movies_list"),
    path("anime/", views.AnimeListView.as_view(), name="anime_list"),
    path("series/", views.SeriesListView.as_view(), name="series_list"),
    path(
        "details/<slug:slug>/", views.MediaDetailsView.as_view(), name="media_details"
    ),
    path(
        "favorite/<slug:slug>/",
        views.ToggleFavoriteView.as_view(),
        name="toggle_favorite",
    ),
]
