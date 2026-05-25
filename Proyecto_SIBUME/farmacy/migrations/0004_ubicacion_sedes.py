# * 0004_ubicacion_sedes.py — asigna una sede a cada medicamento.
# * Los 50 medicamentos se distribuyen cíclicamente entre las 4 sedes.

from django.db import migrations

# * Las 4 sedes de la farmacia
SEDES = ['Sede Cabecera', 'Florida', 'Centro', 'Piedecuesta']


def asignar_sedes(apps, schema_editor):
    Medicamento = apps.get_model('farmacy', 'Medicamento')
    # * itera todos los medicamentos ordenados por id y asigna la sede
    # * usando módulo (%) para ciclar: 0→Cabecera, 1→Florida, 2→Centro, 3→Piedecuesta
    medicamentos = list(Medicamento.objects.order_by('id'))
    for i, med in enumerate(medicamentos):
        med.ubicacion = SEDES[i % len(SEDES)]
    # * bulk_update actualiza todos en una sola consulta SQL
    Medicamento.objects.bulk_update(medicamentos, ['ubicacion'])


def deshacer_sedes(apps, schema_editor):
    # * si se hace rollback, borra todas las ubicaciones
    Medicamento = apps.get_model('farmacy', 'Medicamento')
    Medicamento.objects.update(ubicacion='')


class Migration(migrations.Migration):

    dependencies = [
        ('farmacy', '0003_populate_medicamentos'),
    ]

    operations = [
        migrations.RunPython(asignar_sedes, deshacer_sedes),
    ]
