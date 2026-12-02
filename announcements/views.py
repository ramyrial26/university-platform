from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages

from .models import Announcement
from .forms import AnnouncementForm

def announcement_list(request):
    announcements = Announcement.objects.order_by('-created_at')

    can_manage = (
        request.user.is_authenticated
        and (
            request.user.is_superuser
            or request.user.groups.filter(
                name__in=['Teacher', 'Administrator']
            ).exists()
        )
    )

    return render(
        request,
        'announcements/list.html',
        {
            'announcements': announcements,
            'can_manage': can_manage,
        }
    )

def can_manage_announcements(user):
    return (
        user.is_superuser
        or user.groups.filter(
            name__in=['Teacher', 'Administrator']
        ).exists()
    )


@login_required
@user_passes_test(can_manage_announcements)
def manage_announcements(request):
    if request.user.is_superuser or request.user.groups.filter(
        name='Administrator'
    ).exists():

        announcements = Announcement.objects.all().order_by('-created_at')

    else:
        announcements = Announcement.objects.filter(
            author=request.user
        ).order_by('-created_at')

    return render(
        request,
        'announcements/manage.html',
        {'announcements': announcements}
    )


@login_required
@user_passes_test(can_manage_announcements)
def create_announcement(request):
    if request.method == 'POST':
        form = AnnouncementForm(request.POST)

        if form.is_valid():
            announcement = form.save(commit=False)
            announcement.author = request.user
            announcement.save()

            messages.success(request, 'Announcement created successfully!')
            return redirect('manage_announcements')

    else:
        form = AnnouncementForm()

    return render(
        request,
        'announcements/form.html',
        {
            'form': form,
            'page_title': 'Create Announcement'
        }
    )


@login_required
@user_passes_test(can_manage_announcements)
def edit_announcement(request, pk):
    announcement = get_object_or_404(Announcement, pk=pk)

    is_admin = (
        request.user.is_superuser
        or request.user.groups.filter(name='Administrator').exists()
    )

    if not is_admin and announcement.author != request.user:
        return redirect('manage_announcements')

    if request.method == 'POST':
        form = AnnouncementForm(request.POST, instance=announcement)

        if form.is_valid():
            form.save()
            messages.success(request, 'Announcement updated successfully!')
            return redirect('manage_announcements')

    else:
        form = AnnouncementForm(instance=announcement)

    return render(
        request,
        'announcements/form.html',
        {
            'form': form,
            'page_title': 'Edit Announcement'
        }
    )


@login_required
@user_passes_test(can_manage_announcements)
def delete_announcement(request, pk):
    announcement = get_object_or_404(Announcement, pk=pk)

    is_admin = (
        request.user.is_superuser
        or request.user.groups.filter(name='Administrator').exists()
    )

    if not is_admin and announcement.author != request.user:
        return redirect('manage_announcements')

    if request.method == 'POST':
        announcement.delete()
        messages.success(request, 'Announcement deleted successfully!')

    return redirect('manage_announcements')