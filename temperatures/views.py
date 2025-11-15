from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from .models import CityTemperature
from .serializers import CityTemperatureSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

class CityTemperatureViewSet(viewsets.ModelViewSet):
    """
    API RESTful para gestionar temperaturas por ciudad.
    Permite listar, crear, actualizar y eliminar registros.
    """
    queryset = CityTemperature.objects.all()
    serializer_class = CityTemperatureSerializer
    permission_classes = [AllowAny]

    @swagger_auto_schema(
        operation_description="Listar todas las temperaturas disponibles.",
        responses={200: CityTemperatureSerializer(many=True)}
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Crear una nueva temperatura.",
        request_body=CityTemperatureSerializer,
        responses={201: CityTemperatureSerializer}
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Obtener detalles de una temperatura específica.",
        responses={200: CityTemperatureSerializer}
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Actualizar una temperatura existente.",
        request_body=CityTemperatureSerializer,
        responses={200: CityTemperatureSerializer}
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Eliminar un registro de temperatura.",
        responses={204: 'Registro eliminado correctamente'}
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)
