from django.contrib import admin
from django.urls import path
from catalogo import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("c/<slug:slug>/", views.por_categoria, name="por_categoria"),
    path("p/<slug:slug>/", views.detalle_producto, name="detalle_producto"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
