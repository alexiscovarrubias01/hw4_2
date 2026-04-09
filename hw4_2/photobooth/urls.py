from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("menu/", views.menu, name="menu"), #added / to correct
    path("camera/", views.camera, name="camera"),
    path("final/", views.final, name="final"),
    path("upload/", views.upload, name="upload"),
]