
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages

from .models import Department
from .forms import DepartmentForm


def department_list(request):
    departments = Department.objects.all().order_by('name')

    can_manage = (
        request.user.is_authenticated
        and (
            request.user.is_superuser
            or request.user.groups.filter(name='Administrator').exists()
        )
    )

    return render(
        request,
        'departments/list.html',
        {
            'departments': departments,
            'can_manage': can_manage,
        }
    )

def can_manage_departments(user):
    return (
        user.is_superuser
        or user.groups.filter(name='Administrator').exists()
    )


@login_required
@user_passes_test(can_manage_departments)
def manage_departments(request):
    departments = Department.objects.all().order_by('name')

    return render(
        request,
        'departments/manage.html',
        {'departments': departments}
    )


@login_required
@user_passes_test(can_manage_departments)
def create_department(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Department created successfully!')
            return redirect('manage_departments')
    else:
        form = DepartmentForm()

    return render(request, 'departments/form.html', {
        'form': form,
        'page_title': 'Create Department'
    })


@login_required
@user_passes_test(can_manage_departments)
def edit_department(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=department)

        if form.is_valid():
            form.save()
            messages.success(request, 'Department updated successfully!')
            return redirect('manage_departments')
    else:
        form = DepartmentForm(instance=department)

    return render(request, 'departments/form.html', {
        'form': form,
        'page_title': 'Edit Department'
    })


@login_required
@user_passes_test(can_manage_departments)
def delete_department(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == 'POST':
        department.delete()
        messages.success(request, 'Department deleted successfully!')

    return redirect('manage_departments')
