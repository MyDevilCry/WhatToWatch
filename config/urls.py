from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("main.urls", namespace="main")),
    path("", include("media.urls", namespace="media")),
    path("", include("user.urls", namespace="user")),
    path("__debug__/", include("debug_toolbar.urls", namespace="debug_toolbar")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
