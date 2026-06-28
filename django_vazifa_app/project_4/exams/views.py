from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def exam_schedule(request):
    return HttpResponse('Imtihon jadvali')

def exam_results(request):
    return HttpResponse('Imtixon natijalari')