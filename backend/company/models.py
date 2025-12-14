from django.db import models

class Company(models.Model):
    name = models.CharField(max_length=60)
    contry = models.CharField(max_length=50)
    actual_address = models.CharField(max_length=22)
    employess_count = models.PositiveIntegerField()



    def __str__(self):
        return self.name
    

