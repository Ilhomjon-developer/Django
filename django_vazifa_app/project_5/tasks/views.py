from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def task_list(request):
    return HttpResponse('Vazifalar royxati')

def task_detail(request):
    return HttpResponse('Vazifalar mudati')