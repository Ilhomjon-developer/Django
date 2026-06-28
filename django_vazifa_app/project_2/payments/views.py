from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def checkout(request):
    return HttpResponse('Tolov sahifasi')

def paymet_history(request):
    return HttpResponse('Tolov tarixi')