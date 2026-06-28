from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def author_list(request):
    return HttpResponse('Mualiflar royxati')

def author_biography(request):
    return HttpResponse('Mualif biografiyasi')