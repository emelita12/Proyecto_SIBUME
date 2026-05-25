# Importa el formulario de autenticación incorporado de Django
# AuthenticationForm ya incluye:
#   - Campo 'username' (texto)
#   - Campo 'password' (contraseña oculta)
#   - Validación automática de credenciales contra la base de datos
#   - Verificación de que la cuenta del usuario esté activa
from django.contrib.auth.forms import AuthenticationForm

# Define el formulario de login de la aplicación
# Hereda todo el comportamiento de AuthenticationForm sin modificarlo
# Tener nuestra propia clase permite en el futuro agregar campos extra
# o personalizar la validación sin tocar el código interno de Django
class LoginForm(AuthenticationForm):
    pass  # No agrega ni cambia nada por ahora; hereda todo de AuthenticationForm
