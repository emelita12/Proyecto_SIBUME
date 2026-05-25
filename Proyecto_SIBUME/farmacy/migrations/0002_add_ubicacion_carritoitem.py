# * 0002_add_ubicacion_carritoitem.py — migración de esquema.
# * El 0001_initial ya fue aplicado en una sesión anterior y creó
# * farmacy_medicamento sin la columna ubicacion y sin la tabla CarritoItem.
# * Esta migración corrige eso sin borrar datos existentes.

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        # * depende del 0001_initial ya aplicado en la BD
        ('farmacy', '0001_initial'),
        # * necesita que el modelo User de auth exista
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        # * AddField agrega la columna ubicacion a la tabla farmacy_medicamento.
        # * blank=True y default='' permiten que las filas existentes sean válidas.
        migrations.AddField(
            model_name='medicamento',
            name='ubicacion',
            field=models.CharField(blank=True, default='', max_length=200),
        ),

        # * CreateModel crea la tabla farmacy_carritoitem de cero.
        migrations.CreateModel(
            name='CarritoItem',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('cantidad', models.PositiveIntegerField(default=1)),
                ('medicamento', models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    to='farmacy.medicamento',
                )),
                ('usuario', models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name='carrito',
                    to=settings.AUTH_USER_MODEL,
                )),
            ],
            options={
                # * unique_together evita que el mismo usuario agregue
                # * el mismo medicamento dos veces como filas distintas
                'unique_together': {('usuario', 'medicamento')},
            },
        ),
    ]
