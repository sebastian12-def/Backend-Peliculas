from django.contrib import admin
from django.urls import path, include

# 👇 IMPORTS DE SWAGGER
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# 👇 CONFIGURACIÓN DE SWAGGER
schema_view = get_schema_view(
   openapi.Info(
      title="API Users",
      default_version='v1',
      description="Documentación de la API",
   ),
   public=True,
   permission_classes=[permissions.AllowAny],
)

# 👇 RUTAS
urlpatterns = [
    path('admin/', admin.site.urls),

    # API
    path('api/', include('users.api.router')),

    # SWAGGER
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0)),
]