# my_tennis_club/urls.py
from django.contrib import admin
from django.urls import path, include
from members import views as members_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('members.urls')),
]

# Custom error handlers
handler404 = members_views.custom_404

# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)