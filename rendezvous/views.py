from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import RendezVous
from .forms import RendezVousForm

@login_required
def liste_rdv(request):
    aujourd_hui = timezone.now().date()
    rdv_today = RendezVous.objects.filter(date_heure__date=aujourd_hui).order_by('date_heure')
    rdv_a_venir = RendezVous.objects.filter(
        date_heure__date__gt=aujourd_hui, statut__in=['prevu', 'confirme']
    ).order_by('date_heure')[:10]
    return render(request, 'rendezvous/liste.html', {
        'rdv_today': rdv_today,
        'rdv_a_venir': rdv_a_venir,
        'aujourd_hui': aujourd_hui,
    })

@login_required
def ajouter_rdv(request):
    patient_id = request.GET.get('patient')
    initial = {}
    if patient_id:
        initial['patient'] = patient_id
    if request.method == 'POST':
        form = RendezVousForm(request.POST)
        if form.is_valid():
            rdv = form.save()
            messages.success(request, f"Rendez-vous créé pour {rdv.patient}.")
            return redirect('rendezvous:liste')
    else:
        form = RendezVousForm(initial=initial)
    return render(request, 'rendezvous/form.html', {'form': form, 'titre': 'Nouveau rendez-vous'})

@login_required
def modifier_rdv(request, pk):
    rdv = get_object_or_404(RendezVous, pk=pk)
    if request.method == 'POST':
        form = RendezVousForm(request.POST, instance=rdv)
        if form.is_valid():
            form.save()
            messages.success(request, "Rendez-vous mis à jour.")
            return redirect('rendezvous:liste')
    else:
        form = RendezVousForm(instance=rdv)
    return render(request, 'rendezvous/form.html', {'form': form, 'titre': 'Modifier rendez-vous'})

@login_required
def supprimer_rdv(request, pk):
    rdv = get_object_or_404(RendezVous, pk=pk)
    if request.method == 'POST':
        rdv.delete()
        messages.success(request, "Rendez-vous supprimé.")
        return redirect('rendezvous:liste')
    return render(request, 'rendezvous/confirmer_suppression.html', {'rdv': rdv})
