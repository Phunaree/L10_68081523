from django.shortcuts import render
from .models import Person

def index(request):
    data = Person.objects.all()
    return render(request, 'index.html', {'persons': data})

def form_page(request):
    return render(request, 'form.html')