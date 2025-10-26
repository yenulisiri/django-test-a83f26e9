from django.urls import path
from . import views

urlpatterns = [
    path('calculations/', views.CalculationListCreateView.as_view(), name='calculation-list-create'),
    path('calculations/<int:pk>/', views.CalculationRetrieveUpdateDestroyView.as_view(), name='calculation-retrieve-update-destroy'),
]