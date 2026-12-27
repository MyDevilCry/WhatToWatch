from typing import ClassVar

from django.contrib import admin
from django.contrib.contenttypes.admin import GenericTabularInline

from main.models import Genre, Season, Country, Person
from media.models import Anime, Movie, Series

class SeasonInLine(GenericTabularInline):
    model = Season
    ct_field = 'content_type'
    ct_fk_field = 'object_id'
    extra = 1

@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    search_fields = ("name",)


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}

@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Series)
class SeriesAdmin(admin.ModelAdmin):
    inlines = [SeasonInLine]
    list_display = (
        "title",
        "slug",
        "year",

    )
    prepopulated_fields: ClassVar[dict[str, tuple[str, ...]]] = {"slug": ("title",)}
    search_fields = ("title",)
    autocomplete_fields = ("genre",)

    def save_related(self, request, form, formsets, change):
        super().save_related(request, form, formsets, change)
        if not form.instance.fill_credits:
            form.instance.fill_credits()




@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "slug",
        "year",
    )
    prepopulated_fields: ClassVar[dict[str, tuple[str, ...]]] = {"slug": ("title",)}
    search_fields = ("title",)
    autocomplete_fields = ("genre",)

    def save_related(self, request, form, formsets, change):
        super().save_related(request, form, formsets, change)
        if not form.instance.fill_credits:
            form.instance.fill_credits()


@admin.register(Anime)
class AnimeAdmin(admin.ModelAdmin):
    inlines = [SeasonInLine]
    list_display = (
        "title",
        "slug",
        "year",
    )
    prepopulated_fields: ClassVar[dict[str, tuple[str, ...]]] = {"slug": ("title",)}
    search_fields = ("title",)
    autocomplete_fields = ("genre",)

    def save_related(self, request, form, formsets, change):
        super().save_related(request, form, formsets, change)
        if not form.instance.fill_credits:
            form.instance.fill_credits()

    class Media:
        js = ('js/anime_toggle.js',)
