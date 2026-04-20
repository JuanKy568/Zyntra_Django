from django.contrib import admin
from .models import (
    Usuario, PerfilUsuario, Avatar, Nivel, Rango, ProgresoUsuario, RachaDiaria,
    Rutina, Ejercicio, EjercicioRutina, UsuarioRutina, Entrenamiento,
    PlanNutricional, ComidaPlan, UsuarioPlanNutricional, RegistroComida,
    Logro, UsuarioLogro, ChatConversacion, ChatMensaje
)

admin.site.register(Usuario)
admin.site.register(PerfilUsuario)
admin.site.register(Avatar)
admin.site.register(Nivel)
admin.site.register(Rango)
admin.site.register(ProgresoUsuario)
admin.site.register(RachaDiaria)
admin.site.register(Rutina)
admin.site.register(Ejercicio)
admin.site.register(EjercicioRutina)
admin.site.register(UsuarioRutina)
admin.site.register(Entrenamiento)
admin.site.register(PlanNutricional)
admin.site.register(ComidaPlan)
admin.site.register(UsuarioPlanNutricional)
admin.site.register(RegistroComida)
admin.site.register(Logro)
admin.site.register(UsuarioLogro)
admin.site.register(ChatConversacion)
admin.site.register(ChatMensaje)