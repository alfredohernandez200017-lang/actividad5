from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def estudiantes(request):
    return render(request, 'estudiantes.html')

def administradores(request):
    return render(request, 'administradores.html')

def acerca(request):
    return render(request, 'acerca.html')
