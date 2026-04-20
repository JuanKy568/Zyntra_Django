from rest_framework import serializers
from .models import (
    Usuario, PerfilUsuario, Avatar, Nivel, Rango, ProgresoUsuario, RachaDiaria,
    Rutina, Ejercicio, EjercicioRutina, UsuarioRutina, Entrenamiento,
    PlanNutricional, ComidaPlan, UsuarioPlanNutricional, RegistroComida,
    Logro, UsuarioLogro, ChatConversacion, ChatMensaje
)


class UsuarioSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = Usuario
        fields = [
            "id", "username", "email", "password", "avatar",
            "enabled", "created_at", "updated_at"
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

    def create(self, validated_data):
        password = validated_data.pop("password")
        return Usuario.objects.create_user(password=password, **validated_data)

    def update(self, instance, validated_data):
        password = validated_data.pop("password", None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        if password:
            instance.set_password(password)

        instance.save()
        return instance


class AvatarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Avatar
        fields = "__all__"


class PerfilUsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = PerfilUsuario
        fields = "__all__"


class NivelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Nivel
        fields = "__all__"


class RangoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rango
        fields = "__all__"


class ProgresoUsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProgresoUsuario
        fields = "__all__"
        read_only_fields = ["updated_at"]


class RachaDiariaSerializer(serializers.ModelSerializer):
    class Meta:
        model = RachaDiaria
        fields = "__all__"


class RutinaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rutina
        fields = "__all__"


class EjercicioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ejercicio
        fields = "__all__"


class EjercicioRutinaSerializer(serializers.ModelSerializer):
    class Meta:
        model = EjercicioRutina
        fields = "__all__"


class UsuarioRutinaSerializer(serializers.ModelSerializer):
    class Meta:
        model = UsuarioRutina
        fields = "__all__"


class EntrenamientoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Entrenamiento
        fields = "__all__"


class PlanNutricionalSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlanNutricional
        fields = "__all__"


class ComidaPlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComidaPlan
        fields = "__all__"


class UsuarioPlanNutricionalSerializer(serializers.ModelSerializer):
    class Meta:
        model = UsuarioPlanNutricional
        fields = "__all__"


class RegistroComidaSerializer(serializers.ModelSerializer):
    class Meta:
        model = RegistroComida
        fields = "__all__"


class LogroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Logro
        fields = "__all__"


class UsuarioLogroSerializer(serializers.ModelSerializer):
    class Meta:
        model = UsuarioLogro
        fields = "__all__"


class ChatConversacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChatConversacion
        fields = "__all__"
        read_only_fields = ["creada_en"]


class ChatMensajeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChatMensaje
        fields = "__all__"
        read_only_fields = ["enviado_en"]