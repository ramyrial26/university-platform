from django import forms
from .models import Announcement


class AnnouncementForm(forms.ModelForm):

    class Meta:
        model = Announcement
        fields = ['title', 'content']

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter announcement title'
            }),

            'content': forms.Textarea(attrs={
                'placeholder': 'Write your announcement here...',
                'rows': 6
            }),
        }