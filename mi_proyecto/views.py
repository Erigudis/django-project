from django.http import HttpResponse

def hola_mundo(request):
    return HttpResponse("¡Hola Mundo! Mi primer proyecto Django.")

def otra_vista(request):
    return HttpResponse("Esta es otra página.")