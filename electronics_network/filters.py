import django_filters

from electronics_network.models import Network


class NetworkFilter(django_filters.FilterSet):
    country = django_filters.CharFilter(field_name='country', lookup_expr='icontains')

    class Meta:
        model = Network
        fields = ['country']