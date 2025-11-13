from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from electronics_network.filters import NetworkFilter
from electronics_network.models import Network
from electronics_network.serializers import NetworkSerializer
from users.permissions import IsActiveEmployee


class NetworkViewSet(viewsets.ModelViewSet):
    queryset = Network.objects.all()
    serializer_class = NetworkSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = NetworkFilter
    permission_classes = [IsActiveEmployee]
