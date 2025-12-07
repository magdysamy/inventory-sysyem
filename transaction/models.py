from django.db import models
import uuid
from inventory.models import *
# Create your models here.
class Suplier(models.Model):
    id=models.UUIDField(primary_key=True,default= uuid.uuid4)
    name=models.CharField(max_length=200)
    phone=models.CharField(max_length=200,unique=True)
    address=models.CharField(max_length=200)
    email=models.EmailField(max_length=300,unique=True)
    gstn=models.CharField(max_length=15,unique=True)
    is_deleted=models.BooleanField(default=False)

    def __str__(self):
        return self.name
    
class Purchaseitem(models.Model):
    billno=models.ForeignKey("Purchasebill", on_delete=models.CASCADE,related_name='purchasbillno')
    stock=models.ForeignKey(Stock , on_delete=models.CASCADE ,related_name='purchasitem')
    quent=models.IntegerField(default=1)
    peeprice=models.IntegerField(default=1)
    totalprice=models.IntegerField(default=1)

    def __str__(self):
     return f"bill no: {self.billno.billno} | item = {self.stock.name}"






class Purchasebill(models.Model):
    billno=models.UUIDField(primary_key=True,default=uuid.uuid4)
    time=models.TimeField(auto_now_add=True)
    suplier=models.ForeignKey(Suplier,on_delete=models.CASCADE,related_name='purchassuplier')

    def __str__(self):
        return f"bill no: {str(self.billno)}"

    def get_total_price(self):
        # sourcery skip: inline-immediately-returned-variable, sum-comprehension
        purchaseitem= Purchaseitem.objects.filter(billno=self)
        total =0 
        for item in purchaseitem:
            total +=item.totalprice
            
        return total
        
    def get_item_list(self):
        return Purchaseitem.objects.filter(billno=self)
    

class Purchaseitemdetails(models.Model):
    billno=models.ForeignKey(Purchasebill,on_delete=models.CASCADE,related_name='purchaseitemdetails')
    veh=models.CharField(max_length=50 , blank=True,null=True)
    destination=models.CharField(max_length=50,blank=True,null=True)
    po=models.CharField(max_length=50,blank=True,null=True)
    cgst=models.CharField(max_length=50,blank=True,null=True)
    sgst=models.CharField(max_length=50,blank=True,null=True)
    igst=models.CharField(max_length=50,blank=True,null=True)
    cess=models.CharField(max_length=50,blank=True,null=True)
    tcs=models.CharField(max_length=50,blank=True,null=True)
    total=models.CharField(max_length=50,blank=True,null=True)

    def __str__(self):
        return f"bill no: {str(self.billno.billno)}"