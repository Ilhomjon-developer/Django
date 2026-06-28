from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.


def company_report(request):
    return HttpResponse('Kompaniya hisobotlari')

def efficiency_stat(request):
    return HttpResponse('Kompaniya statistikasi')