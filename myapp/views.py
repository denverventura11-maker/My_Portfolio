from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def profile(request):
    return render(request, 'prof.html')

def achievements(request):
    return render(request, 'achievs.html')

def projects(request):
    return render(request, 'proj.html')

# Create your views here.
