from rest_framework import viewsets, permissions
from .models import (
    Usuario, PerfilUsuario, Avatar, Nivel, Rango, ProgresoUsuario, RachaDiaria,
    Rutina, Ejercicio, EjercicioRutina, UsuarioRutina, Entrenamiento,
    PlanNutricional, ComidaPlan, UsuarioPlanNutricional, RegistroComida,
    Logro, UsuarioLogro, ChatConversacion, ChatMensaje
)
from .serializers import (
    UsuarioSerializer, PerfilUsuarioSerializer, AvatarSerializer, NivelSerializer,
    RangoSerializer, ProgresoUsuarioSerializer, RachaDiariaSerializer,
    RutinaSerializer, EjercicioSerializer, EjercicioRutinaSerializer,
    UsuarioRutinaSerializer, EntrenamientoSerializer, PlanNutricionalSerializer,
    ComidaPlanSerializer, UsuarioPlanNutricionalSerializer, RegistroComidaSerializer,
    LogroSerializer, UsuarioLogroSerializer, ChatConversacionSerializer,
    ChatMensajeSerializer
)


class BaseModelViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated]


class UsuarioViewSet(BaseModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer
    search_fields = ["username", "email"]
    ordering_fields = ["created_at", "updated_at", "username"]

    def get_permissions(self):
        if self.action == "create":
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]


class AvatarViewSet(BaseModelViewSet):
    queryset = Avatar.objects.all()
    serializer_class = AvatarSerializer


class PerfilUsuarioViewSet(BaseModelViewSet):
    queryset = PerfilUsuario.objects.all()
    serializer_class = PerfilUsuarioSerializer


class NivelViewSet(BaseModelViewSet):
    queryset = Nivel.objects.all()
    serializer_class = NivelSerializer


class RangoViewSet(BaseModelViewSet):
    queryset = Rango.objects.all()
    serializer_class = RangoSerializer


class ProgresoUsuarioViewSet(BaseModelViewSet):
    queryset = ProgresoUsuario.objects.all()
    serializer_class = ProgresoUsuarioSerializer


class RachaDiariaViewSet(BaseModelViewSet):
    queryset = RachaDiaria.objects.all()
    serializer_class = RachaDiariaSerializer


class RutinaViewSet(BaseModelViewSet):
    queryset = Rutina.objects.all()
    serializer_class = RutinaSerializer


class EjercicioViewSet(BaseModelViewSet):
    queryset = Ejercicio.objects.all()
    serializer_class = EjercicioSerializer


class EjercicioRutinaViewSet(BaseModelViewSet):
    queryset = EjercicioRutina.objects.all()
    serializer_class = EjercicioRutinaSerializer


class UsuarioRutinaViewSet(BaseModelViewSet):
    queryset = UsuarioRutina.objects.all()
    serializer_class = UsuarioRutinaSerializer


class EntrenamientoViewSet(BaseModelViewSet):
    queryset = Entrenamiento.objects.all()
    serializer_class = EntrenamientoSerializer


class PlanNutricionalViewSet(BaseModelViewSet):
    queryset = PlanNutricional.objects.all()
    serializer_class = PlanNutricionalSerializer


class ComidaPlanViewSet(BaseModelViewSet):
    queryset = ComidaPlan.objects.all()
    serializer_class = ComidaPlanSerializer


class UsuarioPlanNutricionalViewSet(BaseModelViewSet):
    queryset = UsuarioPlanNutricional.objects.all()
    serializer_class = UsuarioPlanNutricionalSerializer


class RegistroComidaViewSet(BaseModelViewSet):
    queryset = RegistroComida.objects.all()
    serializer_class = RegistroComidaSerializer


class LogroViewSet(BaseModelViewSet):
    queryset = Logro.objects.all()
    serializer_class = LogroSerializer


class UsuarioLogroViewSet(BaseModelViewSet):
    queryset = UsuarioLogro.objects.all()
    serializer_class = UsuarioLogroSerializer


class ChatConversacionViewSet(BaseModelViewSet):
    queryset = ChatConversacion.objects.all()
    serializer_class = ChatConversacionSerializer


class ChatMensajeViewSet(BaseModelViewSet):
    queryset = ChatMensaje.objects.all()
    serializer_class = ChatMensajeSerializer