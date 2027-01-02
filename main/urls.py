from django.contrib import admin
from django.urls import path

from main import views
from main.search import SearchView

app_name = "main"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.MainView.as_view(), name="main"),
    path("search/", SearchView.as_view(), name="search"),
]
