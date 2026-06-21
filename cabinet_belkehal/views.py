from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from patients.models import Patient
from rendezvous.models import RendezVous
from facturation.models import Facture

@login_required
def dashboard(request):
    aujourd_hui = timezone.now().date()
    rdv_aujourd_hui = RendezVous.objects.filter(date_heure__date=aujourd_hui).count()
    rdv_list = RendezVous.objects.filter(
        date_heure__date=aujourd_hui
    ).select_related('patient').order_by('date_heure')
    total_patients = Patient.objects.count()
    factures_impayes = Facture.objects.filter(statut__in=['impaye', 'partiel']).count()
    return render(request, 'dashboard.html', {
        'rdv_aujourd_hui': rdv_aujourd_hui,
        'rdv_list': rdv_list,
        'total_patients': total_patients,
        'factures_impayes': factures_impayes,
        'aujourd_hui': aujourd_hui,
    })
