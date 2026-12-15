import datetime
import os

from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from main.services import fetch_movie_data_from_tmdb, fetch_credits_data_from_tmdb


def media_cover_path(instance, filename):
    model_name = instance._meta.model_name
    return os.path.join('cover_image', model_name, filename)

class MediaQuerySet(models.QuerySet):
    def optimized(self):
        return self.prefetch_related("genre")

MediaManager = models.Manager.from_queryset(MediaQuerySet)

def current_year():
    return datetime.date.today().year

class Genre(models.Model):
    name = models.CharField(max_length=100,unique=True,db_index=True,verbose_name="Назва жанру")
    slug = models.SlugField(max_length=250, unique=True, db_index=True)


    def __str__(self):
        return self.name

class Person(models.Model):
    name = models.CharField(
        max_length=100,
    )

    def __str__(self):
        return self.name


class Country(models.Model):
    name = models.CharField(max_length=100,unique=True,db_index=True,verbose_name="Назва країни")
    slug = models.SlugField(max_length=250, unique=True, db_index=True)

    def __str__(self):
        return self.name



class BaseMedia(models.Model):
    slug = models.SlugField(max_length=250, unique=True, db_index=True)
    title = models.CharField(
        max_length=100, verbose_name="Назва", db_index=True
    )
    genre = models.ManyToManyField(Genre, verbose_name="Жанр")
    actors = models.ManyToManyField(Person,verbose_name='Актори',related_name="%(class)s_actor",blank=True)
    directors = models.ManyToManyField(Person,verbose_name='Режисери', related_name="%(class)s_director",blank=True)
    description = models.TextField(
        max_length=5000, blank=True, null=True, verbose_name="Опис"
    )
    is_fetched = models.BooleanField(default=False)
    country = models.ManyToManyField(Country, verbose_name="Країна", related_name="%(class)s_countries")
    year = models.PositiveIntegerField(
        verbose_name="Дата виходу",
        db_index=True,
        validators=[MinValueValidator(1917), MaxValueValidator(current_year)],
    )
    favorite = models.ManyToManyField("user.User",
                                                related_name="favorite_%(class)ss",
                                                blank=True,
                                                verbose_name="В обраному у користувача")
    cover_image = models.ImageField(upload_to=media_cover_path, verbose_name="Обкладинка")

    class Meta:
        abstract = True

    def tmdb_type(self):
        raise NotImplementedError("Define tmdb_type() in the child model")

    def fill_credits(self):

        if self.is_fetched:
            return None
        found = fetch_movie_data_from_tmdb(self.title,self.tmdb_type(),self.year)
        if not found:
            return None
        tmdb = found['id']
        media_type = found['media_type']

        credits_data = fetch_credits_data_from_tmdb(tmdb, media_type)
        if not credits_data:
            return None

        for name in credits_data["actors"]:
            person, created = Person.objects.get_or_create(name=name)
            self.actors.add(person)

        for director_name in credits_data["directors"]:
            person, created = Person.objects.get_or_create(name=director_name)
            self.directors.add(person)

        type(self).objects.filter(pk=self.pk).update(is_fetched=True)

        return None


    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.fill_credits()





class Season(models.Model):
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey('content_type', 'object_id')

    season_number = models.PositiveIntegerField(verbose_name="Номер сезону")
    episodes_count = models.PositiveIntegerField(verbose_name="Кількість серій")

    class Meta:
        verbose_name = "Сезон"
        verbose_name_plural = "Сезони"


