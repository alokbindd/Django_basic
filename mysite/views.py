from django.http import HttpResponse
from django.shortcuts import render
from employees.models import Employees

def home(requests):
    # return HttpResponse('<h1>This is Our HomePage</h1>')
    employees = Employees.objects.all()
    # print(employees)
    context = {
        'employees':employees
    }
    return render(requests,'home.html', context)