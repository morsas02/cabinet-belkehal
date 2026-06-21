from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Patient
from .forms import PatientForm

@login_required
def liste_patients(request):
    query = request.GET.get('q', '')
    patients = Patient.objects.all()
    if query:
        patients = patients.filter(
            Q(nom__icontains=query) | Q(prenom__icontains=query) | Q(telephone__icontains=query)
        )
    return render(request, 'patients/liste.html', {'patients': patients, 'query': query})

@login_required
def detail_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    return render(request, 'patients/detail.html', {'patient': patient})

@login_required
def ajouter_patient(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            patient = form.save()
            messages.success(request, f"Patient {patient} ajouté avec succès.")
            return redirect('patients:detail', pk=patient.pk)
    else:
        form = PatientForm()
    return render(request, 'patients/form.html', {'form': form, 'titre': 'Nouveau patient'})

@login_required
def modifier_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            messages.success(request, "Patient mis à jour.")
            return redirect('patients:detail', pk=patient.pk)
    else:
        form = PatientForm(instance=patient)
    return render(request, 'patients/form.html', {'form': form, 'titre': 'Modifier patient', 'patient': patient})

@login_required
def supprimer_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        patient.delete()
        messages.success(request, "Patient supprimé.")
        return redirect('patients:liste')
    return render(request, 'patients/confirmer_suppression.html', {'patient': patient})
