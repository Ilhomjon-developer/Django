from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.


def create_order(request):
    return HttpResponse('Buyurtma yaratish')

def order_history(request):
    return HttpResponse('Buyurtmalar tarixi')