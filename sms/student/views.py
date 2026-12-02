
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import student, Course

student_data= [
    {'name': 'John', 'age': 20, 'course': 'Math'},
    {'name': 'Jane', 'age': 22, 'course': 'Science'},
    {'name': 'Bob', 'age': 19, 'course': 'History'}
]
# Home page
def home(request):
    return render(request, 'student/index.html')


# About page
def about(request):
    return render(request, 'student/about.html')


# Display all students
def students(request):
    student_data = student.objects.all()
    courses = Course.objects.all()
    course_id = request.GET.get('course', None)
    if course_id:
        course = Course.objects.get(id=course_id)
        student_data = student.objects.filter(course=course)
    return render(request, 'student/students.html', {'students': student_data, 'courses': courses})


# Display individual student
def get_student(request, id):
    std = student.objects.get(id=id)
    return render(request, 'student/student.html', {'student': std})


# Search student using name
def get_student_using_name(request, name):
    std = student.objects.filter(name=name).first()
    return render(request, 'student/student.html', {'student': std})


# Add student
def add_student(request):
    courses = Course.objects.all()
    if request.method == 'POST':
        name = request.POST['name']
        age = int(request.POST['age'])
        course = request.POST['course']
        course = Course.objects.get(id=course)

        student.objects.create(
            name=name,
            age=age,
            course=course
        )

        return redirect('student')

    return render(request, 'student/add_student.html', {'courses': courses})


# Delete student
def delete_student(request, id):
    std = student.objects.get(id=id)
    std.delete()
    return redirect('student')


# Edit student
def edit_student(request, id):
    courses = Course.objects.all()
    std = student.objects.get(id=id)

    if request.method == 'POST':
        std.name = request.POST['name']
        std.age = int(request.POST['age'])
        std.course = Course.objects.get(id=request.POST['course'])

        std.save()

        return redirect('student')

    return render(request, 'student/edit_student.html', {'student': std,'courses': Course,'is logged in': False})
