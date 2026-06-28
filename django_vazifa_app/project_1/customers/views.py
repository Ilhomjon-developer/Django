from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def customer_profil(request):
    return HttpResponse('Mijoz profili')

def customer_dashbord(request):
    return HttpResponse('Mijoz paneli')