from django.urls import path
from . import views

urlpatterns = [
    # Public announcement page
    path('', views.announcement_list, name='announcement_list'),

    # Teacher and administrator management
    path('manage/', views.manage_announcements, name='manage_announcements'),
    path('manage/create/', views.create_announcement, name='create_announcement'),
    path('manage/<int:pk>/edit/', views.edit_announcement, name='edit_announcement'),
    path('manage/<int:pk>/delete/', views.delete_announcement, name='delete_announcement'),
]