from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h1>MSD is capatin of csk</h1>')

def vicecaptain(request):
    return HttpResponse('<h1>Suresh Raina is vice capatin of csk</h1>')