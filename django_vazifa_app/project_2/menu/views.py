from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def menu_categories(request):
    return HttpResponse('Taomlar menyusi')

def dish_detail(request):
    return HttpResponse('Taom tarkibi')