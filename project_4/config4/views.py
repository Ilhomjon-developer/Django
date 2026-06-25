from django.http import HttpResponse


def test1(request):
    return HttpResponse('CodeTech Akademiyasiga xush kelibsiz!')

def test2(request):
    return HttpResponse('Bizning Kurslarimiz')

def test3(request):
    return HttpResponse('Bizning Mentorlarimiz')

def test4(request):
    return HttpResponse('Shaxshiy Sertifikatlar')

def test5(request):
    return HttpResponse('Yangi guruhlarga qabul boshlandi!')