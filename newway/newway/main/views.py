from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("<h3>Business is Nothing without good Code</h3>")

def about(request):
    return HttpResponse("<h3>About is Nothing without Good Start</h3>")