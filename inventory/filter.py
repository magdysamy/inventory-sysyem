import django_filters
from .models import *

class stockfilter(django_filters.FilterSet):
    name=django_filters.CharFilter(lookup_expr='icontains',field_name='name')
    class Meta:
        model=Stock
        fields=['name']