from django.urls import path
from . import views

urlpatterns = [
    path('courses/',views.courses,name='course'),
    path('trainers/',views.trainers,name='trainers'),
    path('students/',views.students,name='student')
]