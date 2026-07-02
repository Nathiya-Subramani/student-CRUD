from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()

    def __str__(self):
        result = f'{self.id}  {self.name}  {self.age}'
        return result
        
    
