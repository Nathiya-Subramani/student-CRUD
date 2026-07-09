from django.shortcuts import render,redirect
from .models import Employee
# Create your views here.
def home(request):
    employee = Employee.objects.all()
    return render(request,"employee/home.html",{"employee":employee})

def create(request):
    if request.method == "POST":
        name = request.POST["name"]
        email = request.POST['email']
        department = request.POST['department']
        salary = request.POST['salary']
        

        Employee.objects.create(name=name,email=email,department=department,salary=salary)
        return redirect('/employee/read/')
    return render(request,"employee/create.html")
        
    
def update(request,id):
    emp = Employee.objects.get(id=id)

    if request.method =="POST":
        emp.name = request.POST["name"]
        emp.email = request.POST['email']
        emp.department = request.POST['department']
        emp.salary = request.POST['salary']
        
        
        
        emp.save()
        return redirect('/employee/read/')
    return render(request,"employee/update.html",{"emp":emp})

def delete(request,id): 
    emp = Employee.objects.get(id=id)
    emp.delete()
    return redirect('/employee/read/')
