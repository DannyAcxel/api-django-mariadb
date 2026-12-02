# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class GatAccesorio(models.Model):
    acc_id = models.AutoField(primary_key=True, db_comment='Id')
    acc_nombre = models.CharField(max_length=255, db_comment='Nombre')
    acc_tipo = models.CharField(max_length=255, db_comment='Tipo')
    acc_precio = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Precio')
    acc_color = models.CharField(max_length=255, db_comment='Color')

    class Meta:
        managed = False
        db_table = 'gat_accesorio'


class GatAccesorioMaterial(models.Model):
    accmat_id = models.AutoField(primary_key=True, db_comment='Id')
    accmat_nombre = models.CharField(max_length=255, db_comment='Nombre')
    accmat_fkaccesorio = models.ForeignKey(GatAccesorio, models.DO_NOTHING, db_column='accmat_fkaccesorio', db_comment='Accesorio')
    accmat_fkmaterial = models.ForeignKey('GatMaterial', models.DO_NOTHING, db_column='accmat_fkmaterial', db_comment='Material')

    class Meta:
        managed = False
        db_table = 'gat_accesorio_material'


class GatAdopcion(models.Model):
    ado_id = models.AutoField(primary_key=True, db_comment='Id')
    ado_fkgato = models.ForeignKey('GatGato', models.DO_NOTHING, db_column='ado_fkgato', db_comment='Gato')
    ado_fecha = models.DateField(db_comment='Fecha')
    ado_estado = models.CharField(max_length=255, db_comment='Estado')
    ado_observacion = models.CharField(max_length=255, db_comment='Observacion')
    ado_responsable = models.CharField(max_length=255, db_comment='Responsable')
    ado_fkduenio = models.ForeignKey('GatDuenio', models.DO_NOTHING, db_column='ado_fkduenio', db_comment='Duenio')
    ado_fkrefugio = models.ForeignKey('GatRefugio', models.DO_NOTHING, db_column='ado_fkrefugio', db_comment='Refugio')

    class Meta:
        managed = False
        db_table = 'gat_adopcion'


class GatAlimento(models.Model):
    ali_id = models.AutoField(primary_key=True, db_comment='Id')
    ali_nombre = models.CharField(max_length=255, db_comment='Nombre')
    ali_marcaalimento = models.CharField(db_column='ali_marcaAlimento', max_length=255, db_comment='MarcaAlimento')  # Field name made lowercase.
    ali_calidad = models.CharField(max_length=255, db_comment='Calidad')
    ali_precio = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Precio')
    ali_fechacaducidad = models.DateField(db_column='ali_fechaCaducidad', db_comment='FechaCaducidad')  # Field name made lowercase.
    ali_fktipoalimento = models.ForeignKey('GatTipoAlimento', models.DO_NOTHING, db_column='ali_fktipoAlimento', db_comment='TipoAlimento')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'gat_alimento'


class GatArena(models.Model):
    are_id = models.AutoField(primary_key=True, db_comment='Id')
    are_nombre = models.CharField(max_length=255, db_comment='Nombre')
    are_tipo = models.CharField(max_length=255, db_comment='Tipo')

    class Meta:
        managed = False
        db_table = 'gat_arena'


class GatCajaArena(models.Model):
    cajare_id = models.AutoField(primary_key=True, db_comment='Id')
    cajare_nombre = models.CharField(max_length=255, db_comment='Nombre')
    cajare_marca = models.CharField(max_length=255, db_comment='Marca')
    cajare_cantidadarena = models.DecimalField(db_column='cajare_cantidadArena', max_digits=12, decimal_places=2, db_comment='CantidadArena')  # Field name made lowercase.
    cajare_tamanio = models.CharField(max_length=255, db_comment='Tamaño')
    cajare_tipo = models.CharField(max_length=255, db_comment='Tipo')
    cajare_fkmaterial = models.ForeignKey('GatMaterial', models.DO_NOTHING, db_column='cajare_fkmaterial', db_comment='Material')
    cajare_fkarena = models.ForeignKey(GatArena, models.DO_NOTHING, db_column='cajare_fkarena', db_comment='Arena')

    class Meta:
        managed = False
        db_table = 'gat_caja_arena'


class GatColorPelaje(models.Model):
    colpel_id = models.AutoField(primary_key=True, db_comment='Id')
    colpel_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'gat_color_pelaje'


class GatComponenteVacuna(models.Model):
    comvac_id = models.AutoField(primary_key=True, db_comment='Id')
    comvac_nombre = models.CharField(max_length=255, db_comment='Nombre')
    comvac_fkvacuna = models.ForeignKey('GatVacuna', models.DO_NOTHING, db_column='comvac_fkvacuna', db_comment='Vacuna')
    comvac_tipo = models.CharField(max_length=255, db_comment='Tipo')
    comvac_cantidad = models.DecimalField(max_digits=15, decimal_places=4, db_comment='Cantidad')
    comvac_estado = models.CharField(max_length=255, db_comment='Estado')
    comvac_costo = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Costo')

    class Meta:
        managed = False
        db_table = 'gat_componente_vacuna'


class GatConsulta(models.Model):
    con_id = models.AutoField(primary_key=True, db_comment='Id')
    con_fkhistorialmedico = models.ForeignKey('GatHistorialMedico', models.DO_NOTHING, db_column='con_fkhistorialMedico', db_comment='HistorialMedico')  # Field name made lowercase.
    con_fecha = models.DateField(db_comment='Fecha')
    con_motivo = models.CharField(max_length=255, db_comment='Motivo')
    con_diagnostico = models.CharField(max_length=255, db_comment='Diagnostico')
    con_costo = models.DecimalField(max_digits=15, decimal_places=4, db_comment='Costo')
    con_estado = models.CharField(max_length=255, db_comment='Estado')
    con_cita = models.IntegerField(db_comment='Cita')
    con_fkveterinario = models.ForeignKey('GatVeterinario', models.DO_NOTHING, db_column='con_fkveterinario', db_comment='Veterinario')
    con_enfermedad = models.CharField(max_length=255, db_comment='Enfermedad')
    con_tratamiento = models.CharField(max_length=255, db_comment='Tratamiento')

    class Meta:
        managed = False
        db_table = 'gat_consulta'


class GatConsultaVacuna(models.Model):
    convac_id = models.AutoField(primary_key=True, db_comment='Id')
    convac_nombre = models.CharField(max_length=255, db_comment='Nombre')
    convac_fkconsulta = models.ForeignKey(GatConsulta, models.DO_NOTHING, db_column='convac_fkconsulta', db_comment='Consulta')
    convac_fkvacuna = models.ForeignKey('GatVacuna', models.DO_NOTHING, db_column='convac_fkvacuna', db_comment='Vacuna')

    class Meta:
        managed = False
        db_table = 'gat_consulta_vacuna'


class GatDesparasitacion(models.Model):
    des_id = models.AutoField(primary_key=True, db_comment='Id')
    des_producto = models.CharField(max_length=255, db_comment='Producto')
    des_fecha = models.DateField(db_comment='Fecha')
    des_dosis = models.DecimalField(max_digits=15, decimal_places=4, db_comment='Dosis')
    des_proximafecha = models.DateField(db_column='des_proximaFecha', db_comment='ProximaFecha')  # Field name made lowercase.
    des_observacion = models.CharField(max_length=255, db_comment='Observacion')
    des_fkveterinario = models.ForeignKey('GatVeterinario', models.DO_NOTHING, db_column='des_fkveterinario', db_comment='Veterinario')
    des_fkgato = models.ForeignKey('GatGato', models.DO_NOTHING, db_column='des_fkgato', db_comment='Gato')

    class Meta:
        managed = False
        db_table = 'gat_desparasitacion'


class GatDuenio(models.Model):
    due_id = models.AutoField(primary_key=True, db_comment='Id')
    due_nombre = models.CharField(max_length=255, db_comment='Nombre')
    due_apellidopaterno = models.CharField(db_column='due_apellidoPaterno', max_length=255, db_comment='ApellidoPaterno')  # Field name made lowercase.
    due_apellidomaterno = models.CharField(db_column='due_apellidoMaterno', max_length=255, db_comment='ApellidoMaterno')  # Field name made lowercase.
    due_genero = models.CharField(max_length=255, db_comment='Género')
    due_edad = models.IntegerField(db_comment='Edad')
    due_telefono = models.CharField(max_length=255, db_comment='Teléfono')
    due_direccion = models.CharField(max_length=255, db_comment='Dirección')
    due_correo = models.CharField(max_length=255, db_comment='Correo')
    due_fecharegistro = models.DateField(db_column='due_fechaRegistro', db_comment='FechaRegistro')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'gat_duenio'


class GatEspecialidad(models.Model):
    esp_id = models.AutoField(primary_key=True, db_comment='Id')
    esp_nombre = models.CharField(max_length=255, db_comment='Nombre')
    esp_descripcion = models.CharField(max_length=255, db_comment='Descripción')
    esp_tipo = models.CharField(max_length=255, db_comment='Tipo')

    class Meta:
        managed = False
        db_table = 'gat_especialidad'


class GatGato(models.Model):
    gat_id = models.AutoField(primary_key=True, db_comment='Id')
    gat_nombre = models.CharField(max_length=255, db_comment='Nombre')
    gat_peso = models.DecimalField(max_digits=15, decimal_places=4, db_comment='Peso')
    gat_edad = models.IntegerField(db_comment='Edad')
    gat_esterilizado = models.IntegerField(db_comment='Esterilizado')
    gat_fkcolorpelaje = models.ForeignKey(GatColorPelaje, models.DO_NOTHING, db_column='gat_fkcolorPelaje', db_comment='ColorPelaje')  # Field name made lowercase.
    gat_saludable = models.IntegerField(db_comment='Saludable')
    gat_fkhistorialmedico = models.ForeignKey('GatHistorialMedico', models.DO_NOTHING, db_column='gat_fkhistorialMedico', db_comment='HistorialMedico')  # Field name made lowercase.
    gat_fkduenio = models.ForeignKey(GatDuenio, models.DO_NOTHING, db_column='gat_fkduenio', db_comment='Duenio')
    gat_fkcajaarena = models.ForeignKey(GatCajaArena, models.DO_NOTHING, db_column='gat_fkcajaArena', db_comment='CajaArena')  # Field name made lowercase.
    gat_fkpelaje = models.ForeignKey('GatPelaje', models.DO_NOTHING, db_column='gat_fkpelaje', db_comment='Pelaje')
    gat_fkraza = models.ForeignKey('GatRaza', models.DO_NOTHING, db_column='gat_fkraza', db_comment='Raza')
    gat_fkalimento = models.ForeignKey(GatAlimento, models.DO_NOTHING, db_column='gat_fkalimento', db_comment='Alimento')
    gat_fkrefugio = models.ForeignKey('GatRefugio', models.DO_NOTHING, db_column='gat_fkrefugio', db_comment='Refugio')

    class Meta:
        managed = False
        db_table = 'gat_gato'


class GatHistorialMedico(models.Model):
    hismed_id = models.AutoField(primary_key=True, db_comment='Id')
    hismed_nombre = models.CharField(max_length=255, db_comment='Nombre')
    hismed_fecha = models.DateField(db_comment='Fecha')
    hismed_observacion = models.CharField(max_length=255, db_comment='Observacion')

    class Meta:
        managed = False
        db_table = 'gat_historial_medico'


class GatJuguete(models.Model):
    jug_id = models.AutoField(primary_key=True, db_comment='Id')
    jug_nombre = models.CharField(max_length=255, db_comment='Nombre')
    jug_precio = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Precio')
    jug_edadrecomendada = models.IntegerField(db_column='jug_edadRecomendada', db_comment='EdadRecomendada')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'gat_juguete'


class GatJugueteMaterial(models.Model):
    jugmat_id = models.AutoField(primary_key=True, db_comment='Id')
    jugmat_fkmaterial = models.ForeignKey('GatMaterial', models.DO_NOTHING, db_column='jugmat_fkmaterial', db_comment='Material')
    jugmat_fkjuguete = models.ForeignKey(GatJuguete, models.DO_NOTHING, db_column='jugmat_fkjuguete', db_comment='Juguete')

    class Meta:
        managed = False
        db_table = 'gat_juguete_material'


class GatMaterial(models.Model):
    mat_id = models.AutoField(primary_key=True, db_comment='Id')
    mat_nombre = models.CharField(max_length=255, db_comment='Nombre')
    mat_tipo = models.CharField(max_length=255, db_comment='Tipo')
    mat_textura = models.CharField(max_length=255, db_comment='Textura')
    mat_color = models.CharField(max_length=255, db_comment='Color')
    mat_descripcion = models.CharField(max_length=255, db_comment='Descripción')

    class Meta:
        managed = False
        db_table = 'gat_material'


class GatPelaje(models.Model):
    pel_id = models.AutoField(primary_key=True, db_comment='Id')
    pel_nombre = models.CharField(max_length=255, db_comment='Nombre')
    pel_tipo = models.CharField(max_length=255, db_comment='Tipo')
    pel_longitud = models.CharField(max_length=255, db_comment='Longitud')
    pel_textura = models.CharField(max_length=255, db_comment='Textura')
    pel_descripcion = models.CharField(max_length=255, db_comment='Descripción')

    class Meta:
        managed = False
        db_table = 'gat_pelaje'


class GatRaza(models.Model):
    raz_id = models.AutoField(primary_key=True, db_comment='Id')
    raz_nombre = models.CharField(max_length=255, db_comment='Nombre')
    raz_origen = models.CharField(max_length=255, db_comment='Origen')
    raz_tamanio = models.CharField(max_length=255, db_comment='Tamaño')
    raz_fkpelaje = models.ForeignKey(GatPelaje, models.DO_NOTHING, db_column='raz_fkpelaje', db_comment='Pelaje')
    raz_caracteristica = models.CharField(max_length=255, db_comment='Caracteristica')

    class Meta:
        managed = False
        db_table = 'gat_raza'


class GatRefugio(models.Model):
    ref_id = models.AutoField(primary_key=True, db_comment='Id')
    ref_nombre = models.CharField(max_length=255, db_comment='Nombre')
    ref_direccion = models.CharField(max_length=255, db_comment='Dirección')
    ref_capacidad = models.IntegerField(db_comment='Capacidad')
    ref_telefono = models.CharField(max_length=255, db_comment='Teléfono')
    ref_responsable = models.CharField(max_length=255, db_comment='Responsable')

    class Meta:
        managed = False
        db_table = 'gat_refugio'


class GatTipoAlimento(models.Model):
    tipali_id = models.AutoField(primary_key=True, db_comment='Id')
    tipali_nombre = models.CharField(max_length=255, db_comment='Nombre')
    tipali_tipo = models.CharField(max_length=255, db_comment='Tipo')
    tipali_hechode = models.CharField(db_column='tipali_hechoDe', max_length=255, db_comment='HechoDe')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'gat_tipo_alimento'


class GatVacuna(models.Model):
    vac_id = models.AutoField(primary_key=True, db_comment='Id')
    vac_nombre = models.CharField(max_length=255, db_comment='Nombre')
    vac_fecha = models.DateField(db_comment='Fecha')
    vac_dosis = models.DecimalField(max_digits=15, decimal_places=4, db_comment='Dosis')
    vac_fechafabricacion = models.DateField(db_column='vac_fechaFabricacion', db_comment='FechaFabricacion')  # Field name made lowercase.
    vac_fabricante = models.CharField(max_length=255, db_comment='Fabricante')
    vac_tipo = models.CharField(max_length=255, db_comment='Tipo')

    class Meta:
        managed = False
        db_table = 'gat_vacuna'


class GatVeterinario(models.Model):
    vet_id = models.AutoField(primary_key=True, db_comment='Id')
    vet_nombre = models.CharField(max_length=255, db_comment='Nombre')
    vet_telefono = models.CharField(max_length=255, db_comment='Teléfono')
    vet_cedula = models.CharField(max_length=255, db_comment='Cedula')
    vet_experiencia = models.IntegerField(db_comment='Experiencia')

    class Meta:
        managed = False
        db_table = 'gat_veterinario'


class GatVeterinarioEspecialidad(models.Model):
    vetesp_id = models.AutoField(primary_key=True, db_comment='Id')
    vetesp_experiencia = models.CharField(max_length=255, db_comment='Experiencia')
    vetesp_fkveterinario = models.ForeignKey(GatVeterinario, models.DO_NOTHING, db_column='vetesp_fkveterinario', db_comment='Veterinario')
    vetesp_fkespecialidad = models.ForeignKey(GatEspecialidad, models.DO_NOTHING, db_column='vetesp_fkespecialidad', db_comment='Especialidad')

    class Meta:
        managed = False
        db_table = 'gat_veterinario_especialidad'
