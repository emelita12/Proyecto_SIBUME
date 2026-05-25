# Importa el módulo models de Django
# Contiene todos los tipos de campo (CharField, IntegerField, etc.)
# y la clase base Model de la que heredan todos los modelos
from django.db import models

# Importa el modelo de usuario incorporado de Django
# Representa a los usuarios registrados en la base de datos
from django.contrib.auth.models import User


# Define la tabla del carrito de compras en la base de datos
# Cada instancia de esta clase es una fila en la tabla farmacy_carritoitem
# Hereda de models.Model para que Django pueda traducirla a SQL
class CarritoItem(models.Model):

    # Campo de clave foránea que relaciona este ítem con un usuario
    # on_delete=CASCADE: si el usuario es eliminado, sus ítems de carrito también se eliminan
    # related_name='carrito': permite acceder a los ítems de un usuario con usuario.carrito.all()
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='carrito')

    # Nombre del medicamento copiado desde database.py al momento de agregar al carrito
    # max_length=200: máximo 200 caracteres permitidos en este campo
    med_nombre = models.CharField(max_length=200)

    # Concentración del medicamento, por ejemplo "500 mg" o "1% Crema"
    # Se guarda junto al nombre para poder identificar medicamentos con igual nombre pero diferente dosis
    med_concentracion = models.CharField(max_length=100)

    # Sede donde se encuentra el medicamento, copiada desde database.py
    # blank=True: permite que este campo quede vacío en formularios
    # default='': valor por defecto si no se proporciona ninguno
    med_ubicacion = models.CharField(max_length=200, blank=True, default='')

    # Cantidad de unidades que el usuario quiere de este medicamento
    # PositiveIntegerField: solo acepta números enteros mayores que cero
    # default=1: si no se especifica, comienza en 1
    cantidad = models.PositiveIntegerField(default=1)

    # Clase interna Meta: configura el comportamiento del modelo
    class Meta:
        # Restricción de unicidad: un mismo usuario no puede tener dos filas
        # con el mismo nombre y concentración de medicamento
        # Si intenta agregarlo de nuevo, la vista incrementa la cantidad en lugar de crear otra fila
        unique_together = ['usuario', 'med_nombre', 'med_concentracion']

    # Método especial que define cómo se muestra este objeto como texto
    # Django lo usa en el panel de administración y en el shell interactivo
    def __str__(self):
        # Devuelve una cadena con formato: "admin — Amoxicilina 500 mg x2"
        return f"{self.usuario.username} — {self.med_nombre} {self.med_concentracion} x{self.cantidad}"
