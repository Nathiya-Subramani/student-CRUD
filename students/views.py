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

def delete(request,id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('home')

def update(request,id):
    student = Student.objects.get(id=id)

    if request.method =="POST":
        student.name = request.POST['name']
        student.age = request.POST['age']
        student.save()
        return redirect('home')
    
    return render(request,'update.html',{'student':student})
    