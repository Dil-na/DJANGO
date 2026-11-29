
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),

    # Display all students
    path('students/', views.students, name='student'),

    # Add student
    path('students/add/', views.add_student, name='add_student'),

    # Display individual student
    path('students/<int:id>/', views.get_student, name='student_detail'),

    # Delete student
    path('students/<int:id>/delete/', views.delete_student, name='delete_student'),

    # Edit student
    path('students/<int:id>/edit/', views.edit_student, name='edit_student'),

    # Search student using name
    path('students/name/<str:name>/', views.get_student_using_name, name='student_by_name'),
]
