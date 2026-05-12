from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h1>King kohli is capatin of rcb</h1>')

def vicecaptain(request):
    return HttpResponse('<h1>AB de villiers is vice capatin of rcb</h1>')
