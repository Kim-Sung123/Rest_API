from django.db import models
from students.models import Student
from courses.models import Course

class Enrollment(models.Model):
    student = models.ForeignKey(Student,on_delete=models.SET_NULL,null=True)
    course = models.ForeignKey(Course,on_delete=models.SET_NULL,null=True)
    enrollDate = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return f"Enrolloment #{self.student.name},{self.course.name}"
        
