from django.db import models

class Tbl_Etudiant(models.Model):
    id = models.AutoField(primary_key=True)
    nom = models.CharField(max_length=250, null=False)
    prenom = models.CharField(max_length=250, null=False)
    adresse = models.TextField(max_length=250, null=False)
    tel = models.CharField(max_length=250, null=False)

    class Meta:
        db_table = 'tb_etudiant'