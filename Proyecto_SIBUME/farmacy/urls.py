# Importa el módulo de administración de Django (panel /admin/)
from django.contrib import admin

# Importa la función path para definir rutas URL
from django.urls import path

# Importa el módulo de vistas de la aplicación farmacy
from farmacy import views

# Lista que Django lee para saber qué función ejecutar según la URL solicitada
urlpatterns = [

    # Ruta del panel de administración de Django
    # URL: /admin/ → abre la interfaz de gestión de modelos y usuarios
    path('admin/', admin.site.urls),

    # Ruta del catálogo principal de medicamentos
    # URL: / (raíz del sitio) → ejecuta la función index en views.py
    # name='index' permite referenciar esta ruta desde plantillas con {% url 'index' %}
    path('', views.index, name='index'),

    # Ruta del formulario de inicio de sesión
    # URL: /login/ → ejecuta la función login_view en views.py
    path('login/', views.login_view, name='login'),

    # Ruta para cerrar sesión
    # URL: /logout/ → ejecuta logout_view, destruye la sesión y redirige al login
    path('logout/', views.logout_view, name='logout'),

    # Ruta para ver el contenido del carrito del usuario autenticado
    # URL: /carrito/ → ejecuta carrito_ver en views.py
    path('carrito/', views.carrito_ver, name='carrito_ver'),

    # Ruta para agregar un medicamento al carrito
    # URL: /carrito/agregar/3/ → el número es el índice del medicamento en database.py
    # <int:med_id> captura ese número y lo pasa como argumento a carrito_agregar
    path('carrito/agregar/<int:med_id>/', views.carrito_agregar, name='carrito_agregar'),

    # Ruta para eliminar un ítem específico del carrito
    # URL: /carrito/eliminar/7/ → el número es el id del registro CarritoItem en la BD
    # <int:item_id> captura ese número y lo pasa como argumento a carrito_eliminar
    path('carrito/eliminar/<int:item_id>/', views.carrito_eliminar, name='carrito_eliminar'),

    # Ruta para vaciar todo el carrito del usuario de una sola vez
    # URL: /carrito/limpiar/ → ejecuta carrito_limpiar en views.py
    path('carrito/limpiar/', views.carrito_limpiar, name='carrito_limpiar'),
]
