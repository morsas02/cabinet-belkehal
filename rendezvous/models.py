from django.db import models
from patients.models import Patient

STATUT_CHOICES = [
    ('prevu', 'Prévu'),
    ('confirme', 'Confirmé'),
    ('annule', 'Annulé'),
    ('termine', 'Terminé'),
]

class RendezVous(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='rendez_vous')
    date_heure = models.DateTimeField(verbose_name="Date et heure")
    motif = models.CharField(max_length=200, verbose_name="Motif de consultation")
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='prevu')
    notes = models.TextField(blank=True, verbose_name="Notes")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient} - {self.date_heure.strftime('%d/%m/%Y %H:%M')}"

    class Meta:
        verbose_name = "Rendez-vous"
        verbose_name_plural = "Rendez-vous"
        ordering = ['date_heure']
