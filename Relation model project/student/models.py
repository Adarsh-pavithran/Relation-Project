from django.db import models



class Course(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name   

  
class Department(models.Model):
   name = models.CharField(max_length=100)
   def __str__(self):
      return self.name


class Student(models.Model):
    name = models.CharField( max_length=100)
    department = models.ForeignKey(
        Department ,
        null= True ,
        blank= True ,
        on_delete=models.CASCADE ,
        related_name='student'

    )

    # many to many
    
    course = models.ManyToManyField(
        Course ,
        null=True ,
        blank=True 

    )


    age = models.IntegerField(
        blank=True ,
        

    )
    
    def __str__(self):
        return self.name
    
#  one to many
    
class Studentprofile(models.Model):
    # one to one realtion
    student = models.OneToOneField(
        Student , 
        on_delete=models.CASCADE
    )
    address = models.TextField()
    phone = models.CharField(max_length=100)

