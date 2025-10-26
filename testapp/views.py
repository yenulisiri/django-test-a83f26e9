from rest_framework import generics
from rest_framework import permissions
from .models import Calculation
from .serializers import CalculationSerializer
from rest_framework.exceptions import ValidationError

class CalculationListCreateView(generics.ListCreateAPIView):
    queryset = Calculation.objects.all().order_by('-timestamp')
    serializer_class = CalculationSerializer
    permission_classes = [permissions.AllowAny] # For simplicity, allow any.  Change in production.

    def handle_exception(self, exc):
        if isinstance(exc, ValidationError):
            return Response(exc.detail, status=400)
        return super().handle_exception(exc)

class CalculationRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Calculation.objects.all()
    serializer_class = CalculationSerializer
    permission_classes = [permissions.AllowAny] # For simplicity, allow any.  Change in production.

    def handle_exception(self, exc):
        if isinstance(exc, ValidationError):
            return Response(exc.detail, status=400)
        return super().handle_exception(exc)