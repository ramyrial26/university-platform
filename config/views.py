from django.shortcuts import render
from university.models import Department
from announcements.models import Announcement
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm


def home(request):
    departments = Department.objects.all()
    announcements = Announcement.objects.order_by('-created_at')[:5]

    context = {
        'departments_count': departments.count(),
        'announcements': announcements,
    }

    return render(request, 'home.html', context)

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {
        'form': form
    })