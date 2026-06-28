from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def active_loans(request):
    return HttpResponse('Ijaraga olingan kitoblar')

def loan_return(request):
    return HttpResponse('Qaytarilgan kitoblar')