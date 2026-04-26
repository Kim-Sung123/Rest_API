from django.db import models

class Course(models.Model):
    name = models.CharField(max_length=100)
    total_lesson = models.BigIntegerField()
    description = models.TextField()
    
    def __str__(self):
        return self.name
