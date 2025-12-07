from django.shortcuts import render , redirect,get_object_or_404
from .filter import * 
from .models import *
from .forms import *
from django_filters.views import FilterView
from django.views import generic
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages
# Create your views here.

class stocklistview(FilterView):
    queryset=Stock.objects.filter(is_deleted=False)
    filterset_class= stockfilter
    template_name='inventory.html'
    context_object_name='stoks'
    paginate_by=10


class createstock(SuccessMessageMixin,generic.CreateView):
    model=Stock
    form_class=stockform
    template_name='create_stock.html'
    success_url='/'
    success_message='stock created succ'

class updatestock(SuccessMessageMixin,generic.UpdateView):
    model=Stock
    form_class=stockform
    template_name='update_stock.html'
    success_url='/stock_list'
    success_message='stock update succ'

class DeleteStock(generic.View):
    template_name = 'delete_stock.html'
    success_message = 'Stock deleted successfully'

    def get(self, request, pk):
        stock = get_object_or_404(Stock, pk=pk)
        return render(request, self.template_name, {'stock': Stock})

    def post(self, request, pk):
        stock = get_object_or_404(Stock, pk=pk)
        stock.is_deleted = True
        stock.save()
        messages.success(request, self.success_message)
        return redirect('stock_list')
