from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from dashboard.views import home_view

urlpatterns = [
                  path("admin/", admin.site.urls),
                  path("accounts/", include("accounts.urls")),
                  path("complaints/", include("complaints.urls")),
                  path("management/", include("management_app.urls")),
                  path("technician/", include("technicians.urls")),
                  path("locations/", include("locations.urls")),
                  path("notifications/", include("notifications.urls")),
                  path("dashboard/", include("dashboard.urls")),

                  # THIS LINE MUST BE EMPTY STRING ""
                  path("", home_view, name="home"),
                  path("home/", home_view, name="home_page"),

              ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)