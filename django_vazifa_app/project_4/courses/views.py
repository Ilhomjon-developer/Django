from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def course_list(request):
    return HttpResponse('Mavjud kurslar royxati')

def course_detail(request):
    return HttpResponse('Kurs dasturi va darslar')
