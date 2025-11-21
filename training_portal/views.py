from django.shortcuts import render
from academy.models import Student,Trainer,Course
def home(request):
    students = Student.objects.all().count()
    trainers = Trainer.objects.all().count()
    courses = Course.objects.all().count()

    context = {
        'students':students,
        'trainers':trainers,
        'courses':courses

    }
    return render(request,'home.html',context)