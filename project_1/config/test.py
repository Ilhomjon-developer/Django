from django.http import HttpResponse

def test1(request):
    return HttpResponse('Hello N84! Bu 1-funksiya.')

def test2(request):
    return HttpResponse('Salom! Bu 2-funksiya.')

def test3(request):
    return HttpResponse('Xush kelibsiz! Bu 3-funksiya.')

def test4(request):
    return HttpResponse('Django juda oson! Bu 4-funksiya.')

def test5(request):
    return HttpResponse('Topshiriq bajarildi! Bu 5-funksiya.')