from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView

urlpatterns = [
                  path("admin/", admin.site.urls),
                  path("accounts/", include("accounts.urls")),
                  path("complaints/", include("complaints.urls")),
                  path("management/", include("management_app.urls")),
                  path("technician/", include("technicians.urls")),
                  path("locations/", include("locations.urls")),
                  path("notifications/", include("notifications.urls")),
                  path("dashboard/", include("dashboard.urls")),

                  # Redirect the root URL to the login page
                  path("", RedirectView.as_view(url="/accounts/login/", permanent=False)),

              ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)