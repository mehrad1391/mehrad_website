from django.db import models

class Teacher(models.Model):
    teachers_full_name =  models.CharField(max_length=100)
    age = models.IntegerField()
    nationality = models.CharField(max_length=100)
    nationality_code = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=100)
    
    def __str__(self):
        return self.teachers_full_name
class Student(models.Model):
    full_name = models.CharField(max_length=100)
    age = models.IntegerField()
    nationality = models.CharField(max_length=100)
    nationality_code = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=100)
    
    def __str__(self):
        return self.full_name
class Event(models.Model):
    events = models.TextField()
    students_login = models.ManyToManyField(
        Student,
    )
    def __str__(self):
        return self.events