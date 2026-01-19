from django.shortcuts import render
from django.http import HttpResponse
from .forms import EmployeeForm
from django.shortcuts import redirect
from .models import Employee

# Create your views here.

#first view (create_view)
def create_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('list')
    else:
        form = EmployeeForm()
    return render(request, 'create.html', {'form':form})

def list_employee(request):
    employee = Employee.objects.all()
    return render(request, 'list.html', {'employees':employee})

def update_employee(request, pk):
    employee = Employee.objects.get(id=pk)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)

        if form.is_valid():
            form.save()
            return redirect('list')
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'update.html', {'form':form})

def del_employee(request, pk):
    #print("DELETE VIEW HIT")
    employee = Employee.objects.get(id= pk)
    if request.method == 'POST':
        employee.delete()
        return redirect('list')
    return redirect('list')

