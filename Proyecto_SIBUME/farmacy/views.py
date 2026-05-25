##################################VISTA PROYECTO SIBUME##################################

#IMPORTACIONES NECESARIAS PARA EL FUNCIONAMIENTO DE LA APLICACIÓN.

# Importa las funciones de autenticación de Django.
from django.contrib.auth import authenticate, login, logout

# Importa el decorador login_required para proteger vistas que solo deben ser accesibles por usuarios autenticados.
from django.contrib.auth.decorators import login_required

# Importa utilidades para generar respuestas HTTP.
# render: combina una plantilla HTML con datos y devuelve la página al navegador.
# redirect: devuelve una respuesta que redirige al navegador a otra URL.
# get_object_or_404: busca un objeto en la BD; si no existe responde con error 404.
from django.shortcuts import render, redirect, get_object_or_404

# Importa el decorador require_POST.
# Se aplica con @require_POST para que la vista solo acepte peticiones de tipo POST.
# Si alguien intenta entrar con GET, Django responde automáticamente con error 405.
from django.views.decorators.http import require_POST

# Importa la lista de medicamentos desde database.py.
# Esta lista vive en memoria (no en la base de datos) y contiene los 50 medicamentos.
from .database import medicamentos

# Importa el modelo CarritoItem para poder leer y escribir en la tabla de la BD.
from .models import CarritoItem

# Importa el formulario de login definido en forms.py.
from .forms import LoginForm


# =============================================================================
# CATÁLOGO DE MEDICAMENTOS
# =============================================================================

################## FUNCIÓN DE BÚSQUEDA Y NORMALIZACIÓN DE TEXTO #######################

# El decorador @login_required protege esta vista. 
# Si el usuario no está autenticado, lo redirige a /login/?next=/.
@login_required
def index(request):
    # Lee el parámetro 'q' de la URL.
    # Si no existe el parámetro, usa cadena vacía como valor por defecto.
    # .strip() elimina espacios en blanco al inicio y al final.
    query = request.GET.get('q', '').strip()

    # Si el usuario escribió algo en el buscador, filtra la lista.
    if query:
        # Recorre todos los medicamentos y conserva solo los que coincidan con lo ingresado.
        # el texto buscado en el nombre, sin importar mayúsculas o minúsculas.
        resultados = [m for m in medicamentos if query.lower() in m['nombre'].lower()]
    else:
        # Sin búsqueda activa, devuelve el catálogo completo.
        resultados = medicamentos

    # Renderiza la plantilla index.html con tres variables disponibles en la plantilla.
    # 'medicamentos': lista ya filtrada (o completa) para mostrar las tarjetas
    # 'total': siempre el total del catálogo completo (50), para el contador
    # 'query': el texto buscado, para mostrarlo de vuelta en el campo de búsqueda
    return render(request, 'farmacy/index.html', {
        'medicamentos': resultados,
        'total': len(medicamentos),
        'query': query,
    })


# =============================================================================
# SHOPPING CART — VER
# =============================================================================

@login_required
def carrito_ver(request):
    # Consulta la base de datos y trae solo los ítems que pertenecen
    # al usuario que está autenticado en esta sesión (request.user).
    items = CarritoItem.objects.filter(usuario=request.user)

    # Renderiza la plantilla carrito.html pasando la lista de ítems
    return render(request, 'farmacy/carrito.html', {'items': items})


# =============================================================================
# CARRITO — AGREGAR
# =============================================================================

@login_required
# Solo acepta peticiones POST; un GET a esta URL devuelve error 405.
@require_POST
def carrito_agregar(request, med_id):
    # Busca en la lista de medicamentos el que tenga el mismo 'id' que llegó en la URL.
    # next() devuelve el primer resultado encontrado; si no hay ninguno devuelve None.
    med = next((m for m in medicamentos if m['id'] == med_id), None)

    # Si el id no corresponde a ningún medicamento, redirige al catálogo sin hacer nada.
    if med is None:
        return redirect('index')

    # get_or_create busca un CarritoItem con ese usuario, nombre y concentración.
    # Si no existe ninguno, lo crea con los valores de 'defaults'.
    # Devuelve dos valores: el objeto (item) y un booleano (created).
    # created=True significa que se acaba de crear; created=False significa que ya existía.
    item, created = CarritoItem.objects.get_or_create(
        usuario=request.user,           # filtra por el usuario autenticado.
        med_nombre=med['nombre'],        # filtra por nombre del medicamento.
        med_concentracion=med['concentracion'],  # filtra por concentración.
        defaults={
            'cantidad': 1,                            # cantidad inicial al crear.
            'med_ubicacion': med.get('ubicacion', ''), # sede copiada del diccionario.
        },
    )

    # Si el ítem ya existía en el carrito (no se creó nuevo), incrementa la cantidad.
    if not created:
        item.cantidad += 1  # suma 1 a la cantidad actual.
        item.save()          # guarda el cambio en la base de datos.

    # Redirige al carrito para que el usuario vea el resultado actualizado.
    return redirect('carrito_ver')


# =============================================================================
# CARRITO — ELIMINAR UN ÍTEM.
# =============================================================================

@login_required
@require_POST
def carrito_eliminar(request, item_id):
    # Busca el CarritoItem por su clave primaria (pk) y además verifica.
    # que pertenezca al usuario autenticado, para que nadie pueda borrar ítems ajenos.
    # Si no existe o no pertenece al usuario, responde con error 404.
    item = get_object_or_404(CarritoItem, pk=item_id, usuario=request.user)

    # Elimina el ítem de la base de datos.
    item.delete()

    # Redirige de vuelta al carrito ya sin el ítem eliminado.
    return redirect('carrito_ver')


# =============================================================================
# CARRITO — VACIAR TODO
# =============================================================================

@login_required
@require_POST
def carrito_limpiar(request):
    # Elimina todos los ítems del carrito que pertenezcan al usuario actual.
    # .delete() ejecuta un solo DELETE en SQL, más eficiente que borrar uno por uno.
    CarritoItem.objects.filter(usuario=request.user).delete()

    # Redirige al carrito, que ahora aparecerá vacío
    return redirect('carrito_ver')


# =============================================================================
# AUTENTICACIÓN — LOGIN
# =============================================================================

def login_view(request):
    # Verifica si el formulario fue enviado (botón "Entrar" presionado).
    if request.method == 'POST':
        # Crea el formulario con los datos enviados por el usuario.
        form = LoginForm(request, data=request.POST)

        # Valida las credenciales contra la base de datos.
        # is_valid() retorna False si el usuario no existe o la contraseña es incorrecta.
        if form.is_valid():
            # Intenta autenticar al usuario con las credenciales limpias del formulario.
            user = authenticate(
                request,
                username=form.cleaned_data['username'],  # nombre de usuario validado
                password=form.cleaned_data['password'],  # contraseña validada
            )

            # Si las credenciales son correctas, user contiene el objeto de usuario.
            if user is not None:
                # Crea la sesión en la base de datos y establece la cookie sessionid.
                login(request, user)

                # Redirige al catálogo principal después del login exitoso.
                return redirect('index')

    else:
        # Si la petición es GET (el usuario acaba de abrir la página), crea un formulario vacío.
        form = LoginForm(request)

    # Renderiza el formulario (vacío en GET, con errores en POST fallido).
    return render(request, 'farmacy/login.html', {'form': form})


# =============================================================================
# AUTENTICACIÓN — LOGOUT
# =============================================================================

def logout_view(request):
    # Destruye la sesión activa del usuario en la base de datos.
    # e invalida la cookie sessionid en el navegador.
    logout(request)

    # Redirige a la página de login después de cerrar sesión.
    return redirect('login')
