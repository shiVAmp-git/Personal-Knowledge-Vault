from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return render(request,'dashboard.html')

def add(request):
    return render(request, 'add.html')