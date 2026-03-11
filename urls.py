from django.http import HttpResponse
from django.contrib import admin
from django.urls import path

def teste(request):
    return HttpResponse("FUNCIONOU")

urlpatterns = [
    path('', teste),
]