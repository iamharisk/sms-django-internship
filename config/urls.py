from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from . import views

urlpatterns = [
    path("admin/", admin.site.urls),

    path("", views.dashboard, name="dashboard"),

    path("departments/", include("departments.urls")),
    path("students/", include("students.urls")),
    path("courses/", include("courses.urls")),
    path("enrollments/", include("courses.enrollment_urls")),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
