from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import (
    UsuarioViewSet, AvatarViewSet, PerfilUsuarioViewSet, NivelViewSet, RangoViewSet,
    ProgresoUsuarioViewSet, RachaDiariaViewSet, RutinaViewSet, EjercicioViewSet,
    EjercicioRutinaViewSet, UsuarioRutinaViewSet, EntrenamientoViewSet,
    PlanNutricionalViewSet, ComidaPlanViewSet, UsuarioPlanNutricionalViewSet,
    RegistroComidaViewSet, LogroViewSet, UsuarioLogroViewSet,
    ChatConversacionViewSet, ChatMensajeViewSet
)

router = DefaultRouter()
router.register(r"usuarios", UsuarioViewSet, basename="usuarios")
router.register(r"avatars", AvatarViewSet, basename="avatars")
router.register(r"perfiles", PerfilUsuarioViewSet, basename="perfiles")
router.register(r"niveles", NivelViewSet, basename="niveles")
router.register(r"rangos", RangoViewSet, basename="rangos")
router.register(r"progresos", ProgresoUsuarioViewSet, basename="progresos")
router.register(r"rachas", RachaDiariaViewSet, basename="rachas")
router.register(r"rutinas", RutinaViewSet, basename="rutinas")
router.register(r"ejercicios", EjercicioViewSet, basename="ejercicios")
router.register(r"ejercicios-rutina", EjercicioRutinaViewSet, basename="ejercicios-rutina")
router.register(r"usuarios-rutina", UsuarioRutinaViewSet, basename="usuarios-rutina")
router.register(r"entrenamientos", EntrenamientoViewSet, basename="entrenamientos")
router.register(r"planes-nutricionales", PlanNutricionalViewSet, basename="planes-nutricionales")
router.register(r"comidas-plan", ComidaPlanViewSet, basename="comidas-plan")
router.register(r"usuarios-plan-nutricional", UsuarioPlanNutricionalViewSet, basename="usuarios-plan-nutricional")
router.register(r"registros-comida", RegistroComidaViewSet, basename="registros-comida")
router.register(r"logros", LogroViewSet, basename="logros")
router.register(r"usuarios-logro", UsuarioLogroViewSet, basename="usuarios-logro")
router.register(r"chat-conversaciones", ChatConversacionViewSet, basename="chat-conversaciones")
router.register(r"chat-mensajes", ChatMensajeViewSet, basename="chat-mensajes")

urlpatterns = [
    path("auth/login/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("auth/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("", include(router.urls)),
]