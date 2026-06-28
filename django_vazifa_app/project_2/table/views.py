from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def table_list(request):
    return HttpResponse('Stollar royxati')

def book_table(request):
    return HttpResponse('Stol band qilsih')