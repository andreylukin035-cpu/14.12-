from django.db import models




class FotbollComand(models.Model):
    name = models.CharField(max_length=35)

class CoachComand(models.Model):
    coach = models.ForeignKey(FotbollComand,on_delete=models.CASCADE)


class Coach(models.Model):
    name = models.CharField(max_length=20)
    age = models.PositiveIntegerField()
    workExperienceYears = models.CharField(max_length=25)
    achievements = models.TextField()


class ManageComand(models.Model):
    manage = models.ForeignKey(FotbollComand,on_delete=models.CASCADE)

class Manage(models.Model):
    name = models.CharField(max_length=22)
    age = models.PositiveIntegerField()
    discription_work = models.TextField()
    contract = models.TextField()





class Playr_fotboll(models.Model):
    name = models.CharField(max_length=15)
    age = models.PositiveIntegerField()
    achievements = models.TextField()
    comand = models.ForeignKey(FotbollComand,on_delete=models.CASCADE)





