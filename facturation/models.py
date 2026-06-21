from django.db import models
from patients.models import Patient
from soins.models import Consultation

STATUT_PAIEMENT = [
    ('impaye', 'Impayé'),
    ('partiel', 'Partiel'),
    ('paye', 'Payé'),
]

class Facture(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='factures')
    date_emission = models.DateField(auto_now_add=True)
    consultations = models.ManyToManyField(Consultation, blank=True)
    montant_total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    montant_paye = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    statut = models.CharField(max_length=10, choices=STATUT_PAIEMENT, default='impaye')
    notes = models.TextField(blank=True)

    def reste_a_payer(self):
        return self.montant_total - self.montant_paye

    def __str__(self):
        return f"Facture #{self.pk} - {self.patient} - {self.date_emission}"

    class Meta:
        verbose_name = "Facture"
        verbose_name_plural = "Factures"
        ordering = ['-date_emission']
