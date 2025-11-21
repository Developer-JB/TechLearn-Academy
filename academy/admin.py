from django.contrib import admin
from . models import Course, Trainer, Student
# Register your models here.

class CourseAdmin(admin.ModelAdmin):
    list_display=['id','course_name','description','duration']
    list_editable = ['duration']
    list_display_links = ['course_name','description']
    #list_filter = ['course_name','description','duration']
    search_fields = ['course_name','description','duration']
    ordering = ['id']

class TrainerAdmin(admin.ModelAdmin):
    list_display = ['full_name','email','expertise']

class StudentAdmin(admin.ModelAdmin):
     list_display_links = ['id','full_name','email']
     list_display=['id','full_name','email']
     ordering = ['-id']

admin.site.register(Course,CourseAdmin)
admin.site.register(Trainer,TrainerAdmin)
admin.site.register(Student,StudentAdmin)