from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, render
from employees.models import Employees

def employees_detail(request,pk):
    # try:
    #     employee = Employees.objects.get(pk=pk)
    #     print(employee)
    # except:
    #     raise Http404
    employee = get_object_or_404(Employees,pk=pk)
    # context = {
    #     'employee':employee,
    #     }
    # print(employee)
    # return HttpResponse(employee)
    return render(request, 'employees_detail.html', context = {'employee':employee})