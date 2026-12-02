from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType

from announcements.models import Announcement


class Command(BaseCommand):
    help = 'Create user groups and configure their permissions'

    def handle(self, *args, **kwargs):

        # Create groups
        student, _ = Group.objects.get_or_create(name='Student')
        teacher, _ = Group.objects.get_or_create(name='Teacher')
        administrator, _ = Group.objects.get_or_create(
            name='Administrator'
        )

        # Get announcement permissions
        content_type = ContentType.objects.get_for_model(Announcement)

        add_permission = Permission.objects.get(
            codename='add_announcement',
            content_type=content_type
        )

        change_permission = Permission.objects.get(
            codename='change_announcement',
            content_type=content_type
        )

        delete_permission = Permission.objects.get(
            codename='delete_announcement',
            content_type=content_type
        )

        view_permission = Permission.objects.get(
            codename='view_announcement',
            content_type=content_type
        )

        # Teacher permissions
        teacher.permissions.set([
            add_permission,
            change_permission,
            delete_permission,
            view_permission
        ])

        # Student permissions
        student.permissions.set([
            view_permission
        ])

        # Administrator gets all permissions
        administrator.permissions.set(
            Permission.objects.all()
        )

        self.stdout.write(
            self.style.SUCCESS('User roles configured successfully!')
        )