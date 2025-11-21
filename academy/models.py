from django.db import models

# Create your models here.
class Course(models.Model):
    course_name = models.CharField(max_length=50)
    description = models.CharField(max_length=500)
    duration = models.IntegerField()
    course_image = models.ImageField(upload_to='course_img/')

    def __str__(self):
        return self.course_name
    

class Trainer(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    expertise = models.ForeignKey(Course, on_delete=models.SET_NULL, blank=True, null=True)
    trainer_photo = models.ImageField(upload_to='trainer_img/')

    def __str__(self):
        return self.first_name
    
    def full_name(self):
        return f'{self.first_name} {self.last_name}'
    

class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    enrolled_course = models.ForeignKey(Course,on_delete=models.SET_NULL, blank=True, null=True)
    trainer = models.ForeignKey(Trainer,on_delete=models.SET_NULL,blank=True, null=True)


    def __str__(self):
        return f'{self.first_name} {self.last_name}'
    
    def full_name(self):
        return f'{self.first_name} {self.last_name}'


