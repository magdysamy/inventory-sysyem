from django.shortcuts import render ,get_object_or_404,redirect
from django.views import generic
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages
from django.core.paginator import Paginator ,EmptyPage ,PageNotAnInteger
from .models import *
from .form import *

# Create your views here.



class Createsupplers(SuccessMessageMixin,generic.CreateView):
    model=Suplier
    form_class=suplersform
    success_message='create supler done '
    success_url='suplier_list'
    template_name='suplier/create_suplier.html'


class Supplerslist(generic.ListView):
    model=Suplier
    queryset=Suplier.objects.filter(is_deleted=False)
    template_name='suplier/suplier_list.html'
    paginate_by=10
    context_object_name='sup'

class Updateupplers(SuccessMessageMixin,generic.UpdateView):
    model=Suplier
    form_class=suplersform
    success_message='update supler done '
    success_url='/transaction/suplier_list'
    template_name='suplier/update_suplier.html'


class Deletedsuplier(generic.View):
    template_name='suplier/deleted_suplier.html'
    success_message='deleted supler done '

    def get(self,request,pk):
        sup=get_object_or_404(Suplier,pk=pk)
        return render(request,self.template_name,{'sup':sup})
    def post(self,request,pk):
        sup=get_object_or_404(Suplier,pk=pk)
        sup.is_deleted = True
        sup.save()
        messages.success(request,self.success_message)
        return redirect('suplier_list')
    


class Purchersview(generic.ListView):
    model=Purchasebill
    template_name= 'purchas/purchas_list.html'
    context_object_name='bills'
    ordering=['-time']
    paginate_by=10

class Selectsuplierlistview(generic.View):
    form_class=Selectsuplierform
    template_name= 'purchas/select_suplier.html'
    
    def get(self,request,*args,**kwargs):
        form=self.form_class
        return render(request,self.template_name,{'form':form})
    
    def post(self,request,*args,**kwargs):
        form=self.form_class(request.POST)
        if form.is_valid():
            suplerid=request.POST.get('suplier')
            supler=get_object_or_404(Suplier,id=suplerid)
            return redirect('new_purchas',supler.id)
        return render(request, self.template_name,{'form':form})

class purchascreateview(generic.View):
        template_name= 'purchas/new_purchas.html'

        def get(self,request,pk):
            formset=PurchaseitemFormset(request.GET or None)
            suplerobj=get_object_or_404(Suplier,pk=pk)
            context={
                'formset' : formset,
                'suplier' : suplerobj
            }
            return render(request,self.template_name,context)
        
        def post(self,request,pk):  # sourcery skip: extract-method
            formset=PurchaseitemFormset(request.POST)
            suplerobj=get_object_or_404(Suplier,pk=pk)
            if formset.is_valid():
                billobj=Purchasebill(suplier=suplerobj)
                billobj.save()
                billdetalobj=Purchaseitemdetails(billno=billobj)
                billdetalobj.save()
                for form in formset:
                    billitem=form.save(commit=False)
                    billitem.billno=billobj
                    stock=get_object_or_404(Stock , name=billitem.stock.name)
                    billitem.totalprice=billitem.peeprice * billitem.quent
                    stock.quantity += billitem.quent
                    stock.save()
                    billitem.save()
                messages.success(request,'good')
                return redirect('purchas_bill',billno=billobj.billno)
                # return redirect('/')
            formset=PurchaseitemFormset(request.GET or None)
            context={
                'formset' : formset,
                'suplier' : suplerobj
            }
            return render(request,self.template_name , context)


class Purchasdeletview(SuccessMessageMixin,generic.DeleteView):
    model=Purchasebill
    template_name= 'purchas/purchas_deleted.html'
    success_url='/transaction/purchas_list'

    def post(self, request, *args, **kwargs):
        self.object=self.get_object()
        items=Purchasebill.objects.filter(billno=self.object.billno)
        for item in items:
            stock=get_object_or_404(Stock,name=item.stock.name)
            if stock.is_deleted == False:
             stock.quantity -= item.quantity
             stock.save()
        messages.success(self.request ,'deleted stock done')
        return super(Purchasdeletview,self).delete(*args,**kwargs)

        # return super().delete(request, *args, **kwargs)



class purchasbullview(generic.View):
    model=Purchasebill
    template_name='bill/purchas_bill.html'
    bill_base='bill/bill_base'
    form_class=Purchesdetailsform

    def get_bill_context(self,billno):
        bill=get_object_or_404(Purchasebill,billno=billno)
        items=Purchaseitem.objects.filter(billno=billno)
        billdetails=get_object_or_404(Purchaseitemdetails,billno=billno)
        return {
            'bill' : bill ,
            'items' : items ,
            'billdetails' : billdetails ,   
            'bill_base' : self.bill_base
        }
    def get (self ,request,billno):
        context =self.get_bill_context(billno)
        return render(request,self.template_name,context)
    
    def post(self ,request,billno):
        billdetailobj=get_object_or_404(Purchaseitemdetails,billno=billno)
        form=self.form_class(request.POST,instance=billdetailobj)

        if form.is_valid():
            form.save()
            messages.success(request,'good joop')
        else:
            messages.error(request,'eroor bill')
        
        context=self.get_bill_context(billno)
        return  render(request,self.template_name,context)
