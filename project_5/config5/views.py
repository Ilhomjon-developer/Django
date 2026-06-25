from django.http import HttpResponse


def test1(request):
    return HttpResponse('CodeTech Smart Kitchen: Oshxona Boshqaruv Paneli')

def test2(request):
    return HttpResponse('Yangi Kelgan Buyurtmalar')

def test3(request):
    return HttpResponse('Tayyorlanish Jarayonida')

def test4(request):
    return HttpResponse('Masalliqlar va Ombor Balansi')

def test5(request):
    return HttpResponse('5-Loyihani 5 Funksiyasi va Topshirigi Muvaffaqiyatli Yakunlandi!')