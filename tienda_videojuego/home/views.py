from django.shortcuts import render


# view de la pagina principal
def index(request):
    return render(request, "home/index.html")


# view de la pagina de contacto
def contacto(request):
    return render(request, "home/contacto.html")
