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
