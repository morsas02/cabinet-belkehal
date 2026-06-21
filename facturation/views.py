from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from patients.models import Patient
from .models import Facture
from .forms import FactureForm

@login_required
def liste_factures(request):
    factures = Facture.objects.select_related('patient').all()
    return render(request, 'facturation/liste.html', {'factures': factures})

@login_required
def detail_facture(request, pk):
    facture = get_object_or_404(Facture, pk=pk)
    return render(request, 'facturation/detail.html', {'facture': facture})

@login_required
def creer_facture(request, patient_pk):
    patient = get_object_or_404(Patient, pk=patient_pk)
    if request.method == 'POST':
        form = FactureForm(request.POST)
        if form.is_valid():
            facture = form.save(commit=False)
            facture.patient = patient
            facture.save()
            form.save_m2m()
            messages.success(request, f"Facture créée pour {patient}.")
            return redirect('facturation:detail', pk=facture.pk)
    else:
        form = FactureForm(initial={'patient': patient})
    return render(request, 'facturation/form.html', {'form': form, 'patient': patient})

@login_required
def marquer_paye(request, pk):
    facture = get_object_or_404(Facture, pk=pk)
    facture.montant_paye = facture.montant_total
    facture.statut = 'paye'
    facture.save()
    messages.success(request, "Facture marquée comme payée.")
    return redirect('facturation:detail', pk=facture.pk)
