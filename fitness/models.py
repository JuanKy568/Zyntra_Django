import uuid
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager


class UUIDBaseModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    class Meta:
        abstract = True


class UsuarioManager(BaseUserManager):
    def create_user(self, email, username, password=None, **extra_fields):
        if not email:
            raise ValueError("El email es obligatorio")
        if not username:
            raise ValueError("El username es obligatorio")

        email = self.normalize_email(email)
        user = self.model(email=email, username=username, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, username, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("enabled", True)
        return self.create_user(email=email, username=username, password=password, **extra_fields)


class Avatar(UUIDBaseModel):
    nombre = models.CharField(max_length=100)
    imagen_url = models.URLField()
    rareza = models.CharField(max_length=50)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre


class Usuario(AbstractBaseUser, PermissionsMixin, UUIDBaseModel):
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    avatar = models.ForeignKey(
        Avatar,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="usuarios",
    )
    enabled = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = UsuarioManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    @property
    def is_active(self):
        return self.enabled

    def __str__(self):
        return self.username


class PerfilUsuario(UUIDBaseModel):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE, related_name="perfil")
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    edad = models.IntegerField()
    peso_actual = models.DecimalField(max_digits=6, decimal_places=2)
    altura = models.DecimalField(max_digits=5, decimal_places=2)
    genero = models.CharField(max_length=50)
    objetivo_fitness = models.CharField(max_length=150)
    nivel_fisico = models.CharField(max_length=50)
    foto_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class Nivel(UUIDBaseModel):
    numero_nivel = models.IntegerField(unique=True)
    xp_requerida = models.IntegerField()
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre


class Rango(UUIDBaseModel):
    nombre = models.CharField(max_length=100, unique=True)
    xp_minima = models.IntegerField()
    xp_maxima = models.IntegerField()

    def __str__(self):
        return self.nombre


class ProgresoUsuario(UUIDBaseModel):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE, related_name="progreso")
    nivel = models.ForeignKey(Nivel, on_delete=models.PROTECT, related_name="progresos")
    rango = models.ForeignKey(Rango, on_delete=models.PROTECT, related_name="progresos")
    xp_total = models.IntegerField(default=0)
    entrenamientos_completados = models.IntegerField(default=0)
    dias_activos = models.IntegerField(default=0)
    calorias_quemadas_total = models.IntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Progreso de {self.usuario.username}"


class RachaDiaria(UUIDBaseModel):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name="rachas")
    fecha = models.DateField()
    entrenamiento_realizado = models.BooleanField(default=False)
    racha_actual = models.IntegerField(default=0)
    mejor_racha = models.IntegerField(default=0)

    class Meta:
        unique_together = ("usuario", "fecha")
        ordering = ["-fecha"]

    def __str__(self):
        return f"{self.usuario.username} - {self.fecha}"


class Rutina(UUIDBaseModel):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    objetivo = models.CharField(max_length=100)
    nivel_dificultad = models.CharField(max_length=50)
    duracion_estimada_min = models.IntegerField()
    predefinida = models.BooleanField(default=False)
    activa = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre


class Ejercicio(UUIDBaseModel):
    nombre = models.CharField(max_length=150)
    grupo_muscular = models.CharField(max_length=100)
    descripcion = models.TextField()
    video_url = models.URLField(blank=True, null=True)
    tipo = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre


class EjercicioRutina(UUIDBaseModel):
    rutina = models.ForeignKey(Rutina, on_delete=models.CASCADE, related_name="ejercicios_rutina")
    ejercicio = models.ForeignKey(Ejercicio, on_delete=models.CASCADE, related_name="rutinas")
    orden = models.IntegerField()
    series = models.IntegerField()
    repeticiones = models.IntegerField()
    peso_sugerido = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    descanso_seg = models.IntegerField()
    notas = models.TextField(blank=True, null=True)

    class Meta:
        unique_together = ("rutina", "orden")
        ordering = ["orden"]

    def __str__(self):
        return f"{self.rutina.nombre} - {self.ejercicio.nombre}"


class UsuarioRutina(UUIDBaseModel):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name="rutinas_usuario")
    rutina = models.ForeignKey(Rutina, on_delete=models.CASCADE, related_name="usuarios_asignados")
    fecha_asignacion = models.DateField()
    personalizada = models.BooleanField(default=False)
    activa = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.usuario.username} - {self.rutina.nombre}"


class Entrenamiento(UUIDBaseModel):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name="entrenamientos")
    rutina = models.ForeignKey(Rutina, on_delete=models.SET_NULL, null=True, blank=True, related_name="entrenamientos")
    fecha_inicio = models.DateTimeField()
    fecha_fin = models.DateTimeField(null=True, blank=True)
    duracion_real_min = models.IntegerField(null=True, blank=True)
    estado = models.CharField(max_length=50)
    esfuerzo_percibido = models.IntegerField()
    calorias_quemadas = models.DecimalField(max_digits=8, decimal_places=2)
    observaciones = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ["-fecha_inicio"]

    def __str__(self):
        return f"{self.usuario.username} - {self.estado}"


class PlanNutricional(UUIDBaseModel):
    nombre = models.CharField(max_length=150)
    objetivo = models.CharField(max_length=100)
    calorias_objetivo = models.IntegerField()
    proteinas_g = models.IntegerField()
    carbohidratos_g = models.IntegerField()
    grasas_g = models.IntegerField()
    nivel = models.CharField(max_length=50)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre


class ComidaPlan(UUIDBaseModel):
    plan_nutricional = models.ForeignKey(
        PlanNutricional,
        on_delete=models.CASCADE,
        related_name="comidas"
    )
    tipo_comida = models.CharField(max_length=50)
    nombre_comida = models.CharField(max_length=150)
    descripcion = models.TextField()
    calorias = models.IntegerField()
    proteinas_g = models.IntegerField()
    carbohidratos_g = models.IntegerField()
    grasas_g = models.IntegerField()
    horario_sugerido = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre_comida


class UsuarioPlanNutricional(UUIDBaseModel):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name="planes_nutricionales")
    plan_nutricional = models.ForeignKey(
        PlanNutricional,
        on_delete=models.CASCADE,
        related_name="usuarios_plan"
    )
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField(null=True, blank=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.usuario.username} - {self.plan_nutricional.nombre}"


class RegistroComida(UUIDBaseModel):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name="registros_comida")
    fecha_hora = models.DateTimeField()
    tipo_comida = models.CharField(max_length=50)
    descripcion = models.TextField()
    calorias = models.IntegerField()
    proteinas_g = models.IntegerField()
    carbohidratos_g = models.IntegerField()
    grasas_g = models.IntegerField()

    class Meta:
        ordering = ["-fecha_hora"]

    def __str__(self):
        return f"{self.usuario.username} - {self.tipo_comida}"


class Logro(UUIDBaseModel):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    categoria = models.CharField(max_length=100)
    xp_otorgada = models.IntegerField()
    icono_url = models.URLField(blank=True, null=True)
    condicion = models.TextField()

    def __str__(self):
        return self.nombre


class UsuarioLogro(UUIDBaseModel):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name="logros_usuario")
    logro = models.ForeignKey(Logro, on_delete=models.CASCADE, related_name="usuarios_logro")
    fecha_desbloqueo = models.DateTimeField()

    class Meta:
        unique_together = ("usuario", "logro")

    def __str__(self):
        return f"{self.usuario.username} - {self.logro.nombre}"


class ChatConversacion(UUIDBaseModel):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name="conversaciones")
    creada_en = models.DateTimeField(auto_now_add=True)
    titulo = models.CharField(max_length=200)
    activa = models.BooleanField(default=True)

    class Meta:
        ordering = ["-creada_en"]

    def __str__(self):
        return self.titulo


class ChatMensaje(UUIDBaseModel):
    conversacion = models.ForeignKey(
        ChatConversacion,
        on_delete=models.CASCADE,
        related_name="mensajes"
    )
    rol = models.CharField(max_length=50)
    contenido = models.TextField()
    enviado_en = models.DateTimeField(auto_now_add=True)
    tokens_usados = models.IntegerField(default=0)

    class Meta:
        ordering = ["enviado_en"]

    def __str__(self):
        return f"{self.rol} - {self.conversacion.titulo}"