from django.urls import path
from .views import *

urlpatterns=[
    path('stock_list',stocklistview.as_view(),name='stock_list'),
    path('create_stock',createstock.as_view(),name='create_stock'),
    path('update_stock/<int:pk>',updatestock.as_view(),name='update_stock'),
    path('delete_stock/<int:pk>',DeleteStock.as_view(),name='delete_stock'),
]