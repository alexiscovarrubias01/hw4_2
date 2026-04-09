from django.template import loader

from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    return render(request, "photobooth/index.html")

def camera(request):
    return render(request, "photobooth/camera.html")        

def final(request):
    return render(request, "photobooth/final.html")

def upload(request):
    return render(request, "photobooth/upload.html")

def menu(request):
    return render(request, "photobooth/menu.html")