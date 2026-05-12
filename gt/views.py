from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h1>Shubman Gill is captain of GT </h1>')

def vicecaptain(request):
    return HttpResponse('<h1>Rashid khan is vicecaptain of GT</h1>')