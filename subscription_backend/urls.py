from django.contrib import admin
from django.urls import path, include, re_path
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)
from django.views.generic import RedirectView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),

    # App endpoints
    path("api/users/", include("users.urls")),
    path("api/plans/", include("plans.urls")),
    path("api/subscriptions/", include("subscriptions.urls")),
    path("api/discounts/", include("discounts.urls")),
    path("api/analytics/", include("analytics.urls")),
    path("api/audits/", include("audits.urls")),

    # API schema + docs
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("swagger/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),

    # Favicon handler (so no 404 in logs)
    path("favicon.ico", RedirectView.as_view(url="/static/favicon.ico")),
    
    # Optional: allow swagger without trailing slash
    re_path(r"^swagger$", SpectacularSwaggerView.as_view(url_name="schema")),
]

# ✅ Only for development (serve static files)
urlpatterns += static(settings.STATIC_URL, document_root=settings.BASE_DIR / "static")
