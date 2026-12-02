
from django.urls import path
from . import views

urlpatterns = [
    path('', views.department_list, name='department_list'),
    path('manage/', views.manage_departments, name='manage_departments'),
    path('manage/create/', views.create_department, name='create_department'),
    path('manage/<int:pk>/edit/', views.edit_department, name='edit_department'),
    path('manage/<int:pk>/delete/', views.delete_department, name='delete_department'),
]
