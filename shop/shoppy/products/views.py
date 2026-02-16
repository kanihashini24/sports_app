from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
def index(request):
    template = loader.get_template('index.html')
    return HttpResponse(template.render())


def home(request):
    return HttpResponse("Hello, Django!")
def about(request):
    return HttpResponse("welcome to about page!")


# Create your views here.
