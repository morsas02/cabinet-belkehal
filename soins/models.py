from django.db import models
from patients.models import Patient

DENTS = [(str(i), f"Dent {i}") for i in list(range(11, 19)) + list(range(21, 29)) +
         list(range(31, 39)) + list(range(41, 49))]

class ActeSoin(models.Model):
    """Catalogue des actes dentaires"""
    code = models.CharField(max_length=20, unique=True)
    nom = models.CharField(max_length=200)
    prix_defaut = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.code} - {self.nom}"

    class Meta:
        verbose_name = "Acte de soin"
        verbose_name_plural = "Actes de soins"

class DossierMedical(models.Model):
    patient = models.OneToOneField(Patient, on_delete=models.CASCADE, related_name='dossier')
    notes_generales = models.TextField(blank=True)

    def __str__(self):
        return f"Dossier de {self.patient}"

class Consultation(models.Model):
    dossier = models.ForeignKey(DossierMedical, on_delete=models.CASCADE, related_name='consultations')
    date = models.DateField(auto_now_add=True)
    diagnostic = models.TextField(verbose_name="Diagnostic")
    traitement = models.TextField(verbose_name="Traitement effectué")
    dent = models.CharField(max_length=3, choices=DENTS, blank=True, verbose_name="Dent concernée")
    acte = models.ForeignKey(ActeSoin, on_delete=models.SET_NULL, null=True, blank=True)
    cout = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="Coût (DZD)")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.dossier.patient} - {self.date} - {self.diagnostic[:40]}"

    class Meta:
        verbose_name = "Consultation"
        verbose_name_plural = "Consultations"
        ordering = ['-date']
