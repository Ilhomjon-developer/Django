from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def book_catalog(request):
    return HttpResponse('Kitoblar katalogi')

def book_search(request):
    return HttpResponse('Kitoblarni qidirish')