from rest_framework.routers import DefaultRouter
from users.api.views import UserApiViewSet, PeliculaViewSet

router_user = DefaultRouter()

router_user.register('users', UserApiViewSet, basename='users')
router_user.register('peliculas', PeliculaViewSet, basename='peliculas')

urlpatterns = router_user.urls