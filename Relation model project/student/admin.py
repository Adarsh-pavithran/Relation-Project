from django.contrib import admin
from . models import Student , Studentprofile , Department , Course

# Register your models here.

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['id','name','age' ,'department_id']

@admin.register(Studentprofile)
class StudentprofileAdmin(admin.ModelAdmin):
    list_display = ['id','student' ,'address','phone']

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display =['id' , 'name']

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['id','name']



    