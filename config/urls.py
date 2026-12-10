from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('reports.urls')),
    path('', include('reports.web_urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)