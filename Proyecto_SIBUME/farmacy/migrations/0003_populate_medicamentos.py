# * 0002_populate_medicamentos.py — migración de datos (data migration).
# * A diferencia de las migraciones de esquema (que crean/alteran tablas),
# * esta migración inserta filas iniciales en la tabla Medicamento.
# * Se ejecuta automáticamente con "python manage.py migrate".

from django.db import migrations

# * Lista con los 50 medicamentos originales de database.py.
# * Se copian aquí para que la migración sea auto-contenida y no dependa
# * del archivo database.py en tiempo de ejecución.
MEDICAMENTOS_INICIALES = [
    {"nombre": "Acetaminofén",        "concentracion": "500 mg",                "cantidad": 150},
    {"nombre": "Acetaminofén",        "concentracion": "150 mg/5 ml Jarabe",    "cantidad": 45},
    {"nombre": "Ácido Acetilsalicílico","concentracion": "100 mg",              "cantidad": 200},
    {"nombre": "Albendazol",          "concentracion": "400 mg",                "cantidad": 30},
    {"nombre": "Alopurinol",          "concentracion": "100 mg",                "cantidad": 0},
    {"nombre": "Amoxicilina",         "concentracion": "500 mg",                "cantidad": 80},
    {"nombre": "Amlodipino",          "concentracion": "5 mg",                  "cantidad": 120},
    {"nombre": "Atorvastatina",       "concentracion": "20 mg",                 "cantidad": 95},
    {"nombre": "Atorvastatina",       "concentracion": "40 mg",                 "cantidad": 0},
    {"nombre": "Azitromicina",        "concentracion": "500 mg",                "cantidad": 25},
    {"nombre": "Beclometasona",       "concentracion": "250 mcg Inhalador",     "cantidad": 15},
    {"nombre": "Captopril",           "concentracion": "25 mg",                 "cantidad": 60},
    {"nombre": "Carbamacepina",       "concentracion": "200 mg",                "cantidad": 40},
    {"nombre": "Cefalexina",          "concentracion": "500 mg",                "cantidad": 55},
    {"nombre": "Ciprofloxacino",      "concentracion": "500 mg",                "cantidad": 30},
    {"nombre": "Clonazepam",          "concentracion": "2 mg",                  "cantidad": 10},
    {"nombre": "Clotrimazol",         "concentracion": "1% Crema",              "cantidad": 20},
    {"nombre": "Diclofenaco",         "concentracion": "50 mg",                 "cantidad": 110},
    {"nombre": "Diosmina",            "concentracion": "500 mg",                "cantidad": 0},
    {"nombre": "Doxiciclina",         "concentracion": "100 mg",                "cantidad": 35},
    {"nombre": "Enalapril",           "concentracion": "20 mg",                 "cantidad": 140},
    {"nombre": "Espironolactona",     "concentracion": "25 mg",                 "cantidad": 50},
    {"nombre": "Fluconazol",          "concentracion": "150 mg",                "cantidad": 18},
    {"nombre": "Fluoxetina",          "concentracion": "20 mg",                 "cantidad": 45},
    {"nombre": "Furosemida",          "concentracion": "40 mg",                 "cantidad": 75},
    {"nombre": "Glibenclamida",       "concentracion": "5 mg",                  "cantidad": 90},
    {"nombre": "Hidroclorotiazida",   "concentracion": "25 mg",                 "cantidad": 130},
    {"nombre": "Ibuprofeno",          "concentracion": "400 mg",                "cantidad": 200},
    {"nombre": "Ibuprofeno",          "concentracion": "600 mg",                "cantidad": 0},
    {"nombre": "Insulina Glargina",   "concentracion": "100 UI/ml",             "cantidad": 12},
    {"nombre": "Loratadina",          "concentracion": "10 mg",                 "cantidad": 300},
    {"nombre": "Losartán Potásico",   "concentracion": "50 mg",                 "cantidad": 500},
    {"nombre": "Losartán Potásico",   "concentracion": "100 mg",                "cantidad": 0},
    {"nombre": "Metformina",          "concentracion": "850 mg",                "cantidad": 400},
    {"nombre": "Metimazol",           "concentracion": "5 mg",                  "cantidad": 20},
    {"nombre": "Metoclopramida",      "concentracion": "10 mg",                 "cantidad": 65},
    {"nombre": "Metoprolol Succinato","concentracion": "50 mg",                 "cantidad": 85},
    {"nombre": "Naproxeno",           "concentracion": "500 mg",                "cantidad": 120},
    {"nombre": "Nifedipino",          "concentracion": "30 mg",                 "cantidad": 40},
    {"nombre": "Nitrofurantoína",     "concentracion": "100 mg",                "cantidad": 25},
    {"nombre": "Omeprazol",           "concentracion": "20 mg",                 "cantidad": 600},
    {"nombre": "Prednisolona",        "concentracion": "5 mg",                  "cantidad": 55},
    {"nombre": "Propranolol",         "concentracion": "40 mg",                 "cantidad": 70},
    {"nombre": "Ranitidina",          "concentracion": "150 mg",                "cantidad": 0},
    {"nombre": "Salbutamol",          "concentracion": "100 mcg Inhalador",     "cantidad": 30},
    {"nombre": "Sertralina",          "concentracion": "50 mg",                 "cantidad": 20},
    {"nombre": "Sulfato Ferroso",     "concentracion": "200 mg",                "cantidad": 180},
    {"nombre": "Tamsulosina",         "concentracion": "0.4 mg",                "cantidad": 50},
    {"nombre": "Tramadol",            "concentracion": "50 mg",                 "cantidad": 0},
    {"nombre": "Vitamina C",          "concentracion": "500 mg",                "cantidad": 250},
]


def insertar_medicamentos(apps, schema_editor):
    # * apps.get_model() obtiene la versión "histórica" del modelo tal como
    # * existía en este punto de la migración. No se usa la clase directamente
    # * para evitar problemas si el modelo cambia en el futuro.
    Medicamento = apps.get_model('farmacy', 'Medicamento')
    # * bulk_create inserta todas las filas en una sola consulta SQL,
    # * mucho más eficiente que 50 llamadas individuales a .create()
    Medicamento.objects.bulk_create([
        Medicamento(**datos) for datos in MEDICAMENTOS_INICIALES
    ])


def eliminar_medicamentos(apps, schema_editor):
    # * función inversa: se ejecuta si se hace "migrate --reverse" (rollback).
    # * Borra todos los medicamentos para dejar la tabla vacía como estaba.
    Medicamento = apps.get_model('farmacy', 'Medicamento')
    Medicamento.objects.all().delete()


class Migration(migrations.Migration):

    # * depende de 0002 para garantizar que ubicacion ya exista en la tabla
    # * antes de intentar insertar filas que incluyen ese campo.
    dependencies = [
        ('farmacy', '0002_add_ubicacion_carritoitem'),
    ]

    operations = [
        # * RunPython ejecuta una función Python dentro de la migración.
        # * Primer argumento: función que aplica el cambio (forward).
        # * Segundo argumento: función que lo deshace (reverse/rollback).
        migrations.RunPython(insertar_medicamentos, eliminar_medicamentos),
    ]
