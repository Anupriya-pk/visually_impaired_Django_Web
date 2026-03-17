from django.db import models

# Create your models here.


class Login(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    type=models.CharField(max_length=100)




class Department(models.Model):
    dept_name=models.CharField(max_length=100)


class Course (models.Model):
    course_name = models.CharField(max_length=100)
    DEPARTMENT = models.ForeignKey(Department, on_delete=models.CASCADE)


class Staff(models.Model):
    name = models.CharField(max_length=100)
    mail = models.CharField(max_length=100)
    photo = models.CharField(max_length=100)
    qualification = models.CharField(max_length=100)
    phone = models.BigIntegerField()
    COURSE = models.ForeignKey(Course, on_delete=models.CASCADE)
    LOGIN = models.ForeignKey(Login, on_delete=models.CASCADE)

class Student(models.Model):
    name=models.CharField(max_length=100)
    photo=models.CharField(max_length=500)
    dob=models.DateField()
    pin=models.BigIntegerField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    email=models.CharField(max_length=100)
    post=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    parent_name=models.CharField(max_length=100)
    parent_email=models.CharField(max_length=100)
    parent_phone=models.BigIntegerField()
    LOGIN=models.ForeignKey(Login,on_delete=models.CASCADE)



class Feedback(models.Model):
    date = models.DateField()
    feedback = models.CharField(max_length=100)
    STUDENT = models.ForeignKey(Student, on_delete=models.CASCADE)


class Complaints(models.Model):
    date = models.DateField()
    complaints = models.CharField(max_length=100)
    reply = models.CharField(max_length=100)
    status = models.CharField(max_length=100)
    STUDENT = models.ForeignKey(Student, on_delete=models.CASCADE)


class Chat(models.Model):
    date = models.DateField()
    message = models.CharField(max_length=100)
    from_ID = models.ForeignKey(Login, on_delete=models.CASCADE, related_name='ab')
    to_ID = models.ForeignKey(Login, on_delete=models.CASCADE, related_name='bc')


class Anomalies(models.Model):
    date = models.DateField()
    anomaly = models.CharField(max_length=100)
    photo = models.CharField(max_length=500)
    type = models.CharField(max_length=100)
    time = models.CharField(max_length=100)
    STUDENT = models.ForeignKey(Student, on_delete=models.CASCADE)

class Emotion(models.Model):
    STUDENT = models.ForeignKey(Student, on_delete=models.CASCADE)
    date = models.DateField()
    emotion = models.CharField(max_length=100)