from django.shortcuts import render

# Create your views here.

def Home(request):
    return render(request,'home.html')

def About(request):
    return render(request,'about.html')

def Courses(request):
    return render(request,'courses.html')

def Trainer(request):
    return render(request,'trainer.html')

def Internship(request):
    return render(request,'internship.html')


