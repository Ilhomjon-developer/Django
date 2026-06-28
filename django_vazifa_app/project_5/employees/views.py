from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def employee_list(request):
    return HttpResponse('Xodimlar royxati')

def employee_card(request):
    return HttpResponse('Xodimning shaxsiy malumotlari')