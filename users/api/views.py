from rest_framework.viewsets import ModelViewSet
from users.models import User, Pelicula
from .serializers import UserSerializer, PeliculaSerializer
from rest_framework.permissions import AllowAny


class UserApiViewSet(ModelViewSet):
    serializer_class = UserSerializer
    queryset = User.objects.all()
    permission_classes = [AllowAny]


class PeliculaViewSet(ModelViewSet):
    serializer_class = PeliculaSerializer
    queryset = Pelicula.objects.all()
    permission_classes = [AllowAny]