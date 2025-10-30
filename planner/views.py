from django.shortcuts import render
from django.http import HttpResponse
from .models import *

# Create your views here.

def index(request):
    return render(request, "planner/index.html")

def materials(request):
    materials = Material.objects.all()
    return render(request, "planner/materials.html", {
        "materials": materials
    })