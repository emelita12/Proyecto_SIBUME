# * 0005 — elimina el modelo Medicamento de la BD (los datos viven en database.py)
# * y cambia CarritoItem para guardar nombre/concentracion/ubicacion como texto
# * en lugar de una FK a la tabla que ya no existirá.

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('farmacy', '0004_ubicacion_sedes'),
    ]

    operations = [
        # * 1. Agregar los tres campos de texto al CarritoItem
        migrations.AddField(
            model_name='carritoitem',
            name='med_nombre',
            field=models.CharField(max_length=200, default=''),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='carritoitem',
            name='med_concentracion',
            field=models.CharField(max_length=100, default=''),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='carritoitem',
            name='med_ubicacion',
            field=models.CharField(max_length=200, blank=True, default=''),
        ),

        # * 2. Reemplazar el unique_together basado en FK por uno basado en texto
        migrations.AlterUniqueTogether(
            name='carritoitem',
            unique_together={('usuario', 'med_nombre', 'med_concentracion')},
        ),

        # * 3. Quitar el campo FK ahora que el unique_together ya no lo usa
        migrations.RemoveField(
            model_name='carritoitem',
            name='medicamento',
        ),

        # * 4. Eliminar la tabla farmacy_medicamento completa
        migrations.DeleteModel(
            name='Medicamento',
        ),
    ]
