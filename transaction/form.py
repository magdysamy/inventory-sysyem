from django import forms 
from .models import *
from inventory.models import *
from django.forms import inlineformset_factory

class suplersform(forms.ModelForm):
    class Meta:
        model=Suplier
        fields=('name','phone','address','email','gstn')


class Selectsuplierform(forms.ModelForm):
    def __init__(self,*args ,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['suplier'].queryset= Suplier.objects.filter(is_deleted =False)
        self.fields['suplier'].widget.attrs.update({'class':'textinput form-control'})

    class Meta:
        model=Purchasebill
        fields=['suplier']

class Purchaseitemfrm(forms.ModelForm):
    def __init__(self,*args ,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['stock'].queryset= Stock.objects.filter(is_deleted =False)
        self.fields['stock'].widget.attrs.update({'class':'textinput form-control setprice stock', 'required':'true'})
        self.fields['quent'].widget.attrs.update({'class':'textinput form-control setprice quent','min':'1', 'required':'true'})
        self.fields['peeprice'].widget.attrs.update({'class':'textinput form-control setprice peeprice','min':'1', 'required':'true'})
    class Meta:
        model=Purchaseitem
        fields=['stock','quent','peeprice']

# PurchaseitemFormset=formset_factory(Purchaseitem,extra=1)
PurchaseitemFormset = inlineformset_factory(
    Purchasebill,          # الأب (الفاتورة)
    Purchaseitem,          # الابن (items)
    form=Purchaseitemfrm,  # الفورم بتاع كل صف
    extra=1
)

class Purchesdetailsform(forms.ModelForm):
    class Meta:
        model=Purchaseitemdetails
        fields=['veh','destination','po','cgst','sgst','igst','cess','tcs','total']