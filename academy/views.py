from django.shortcuts import render
from academy.models import Student,Trainer,Course
# Create your views here.

def courses(request):
    courses = Course.objects.all()
    context = {
        'courses':courses
    }

    return render(request,'courses.html',context)

def trainers(request):
    trainers = Trainer.objects.all()
    context = {
        'trainers':trainers
    }

    return render(request,'trainers.html',context)

def students(request):
    students = Student.objects.all()
    context = {
        'students':students
    }

    return render(request,'student.html',context)
    
