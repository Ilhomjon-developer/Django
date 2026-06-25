from django.http import HttpResponse


def test1(request):
    return HttpResponse('CodeTech Online Kutubxona ')

def test2(request):
    return HttpResponse('Kitoblar Katalogi')

def test3(request):
    return HttpResponse('Bizning Mualliflar')

def test4(request):
    return HttpResponse('Audio Kitoblar')

def test5(request):
    return HttpResponse('Shaxsiy Kabinet')