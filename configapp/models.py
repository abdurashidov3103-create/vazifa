from django.db import models

# Create your models here.
class Client(models.Model):
    Name=models.CharField(max_length=100)
    Email=models.EmailField()
    Number=models.CharField(max_length=20)
    Subject = models.CharField(max_length=30)
    Message=models.TextField(null=True, blank=True)
    def __str__(self):
        return f"{self.Name} {self.Subject}"