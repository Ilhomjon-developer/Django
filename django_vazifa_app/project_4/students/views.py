from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def stdent_list(request):
    return HttpResponse('Talabalar royxati')

def student_profile(request):
    return HttpResponse('Talabaning shaxsiy profili')