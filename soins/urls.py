from django.urls import path
from . import views

app_name = 'soins'

urlpatterns = [
    path('patient/<int:patient_pk>/', views.dossier_patient, name='dossier'),
    path('patient/<int:patient_pk>/consultation/', views.ajouter_consultation, name='ajouter_consultation'),
]
