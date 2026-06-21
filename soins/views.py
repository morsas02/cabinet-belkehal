from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from patients.models import Patient
from .models import DossierMedical, Consultation
from .forms import ConsultationForm

@login_required
def dossier_patient(request, patient_pk):
    patient = get_object_or_404(Patient, pk=patient_pk)
    dossier, created = DossierMedical.objects.get_or_create(patient=patient)
    consultations = dossier.consultations.all()
    return render(request, 'soins/dossier.html', {
        'patient': patient,
        'dossier': dossier,
        'consultations': consultations,
    })

@login_required
def ajouter_consultation(request, patient_pk):
    patient = get_object_or_404(Patient, pk=patient_pk)
    dossier, _ = DossierMedical.objects.get_or_create(patient=patient)
    if request.method == 'POST':
        form = ConsultationForm(request.POST)
        if form.is_valid():
            consultation = form.save(commit=False)
            consultation.dossier = dossier
            consultation.save()
            messages.success(request, "Consultation ajoutée.")
            return redirect('soins:dossier', patient_pk=patient_pk)
    else:
        form = ConsultationForm()
    return render(request, 'soins/form_consultation.html', {
        'form': form, 'patient': patient, 'titre': 'Nouvelle consultation'
    })
