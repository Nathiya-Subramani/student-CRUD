from django.shortcuts import render,redirect
from . models import Student
# Create your views here.

def home(request):
    student = Student.objects.all()
    return render(request,'home.html',{'student':student})

def create(request):
    if request.method == "POST":
        name=request.POST['name']
        age=request.POST['age']

        Student.objects.create(
            name=name,
            age=age
        )
        return redirect('home')
    return render(request,'create.html')