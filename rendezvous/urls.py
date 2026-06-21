from django.urls import path
from . import views

app_name = 'rendezvous'

urlpatterns = [
    path('', views.liste_rdv, name='liste'),
    path('nouveau/', views.ajouter_rdv, name='ajouter'),
    path('<int:pk>/modifier/', views.modifier_rdv, name='modifier'),
    path('<int:pk>/supprimer/', views.supprimer_rdv, name='supprimer'),
]
