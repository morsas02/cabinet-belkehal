from django.urls import path
from . import views

app_name = 'facturation'

urlpatterns = [
    path('', views.liste_factures, name='liste'),
    path('<int:pk>/', views.detail_facture, name='detail'),
    path('patient/<int:patient_pk>/creer/', views.creer_facture, name='creer'),
    path('<int:pk>/payer/', views.marquer_paye, name='marquer_paye'),
]
