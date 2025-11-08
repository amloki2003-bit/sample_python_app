from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def v1(request):
    return HttpResponse("<h1>this is v1 view for sampleapp1<h1>")
def v2(request):
    return HttpResponse("<h1>this is v2 view for sampleapp1<h1>")