from django.urls import path
from .views import *

urlpatterns=[
    path('create_suplier',Createsupplers.as_view(),name='create_suplier'),
    path('suplier_list',Supplerslist.as_view(),name='suplier_list'),
    path('update_suplier/<str:pk>',Updateupplers.as_view(),name='update_suplier'),
    path('deleted_suplier/<str:pk>',Deletedsuplier.as_view(),name='deleted_suplier'),
    path('purchas_list/',Purchersview.as_view(),name='purchas_list'),
    path('select_suplier',Selectsuplierlistview.as_view(),name='select_suplier'),
    path('new_purchas/<str:pk>',purchascreateview.as_view(),name='new_purchas'),
    path('purchas_deleted/<str:pk>',Purchasdeletview.as_view(),name='purchas_deleted'),
    path('purchas_bill/<str:billno>',purchasbullview.as_view(),name='purchas_bill'),
    
]