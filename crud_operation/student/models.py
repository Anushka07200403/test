from django.db import models

# Create your models here.

class studentinfo(models.Model):
    fullname=models.CharField(max_length=50)
    email=models.CharField(max_length=100)
    password=models.CharField(max_length=50)
    contact=models.IntegerField()
    address=models.CharField(max_length=100,default='0')
    photo=models.FileField(upload_to='images')

class employee(models.Model):
    name=models.CharField(max_length=50)
    photo=models.FileField(upload_to='images')

class person(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)

    # Textarea field (e.g. bio or description)
    bio = models.TextField(blank=True, null=True)

    # Radio button field (choice between options)
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True, null=True)

    # Dropdown field (select from options)
    country = models.CharField(max_length=100, choices=[
        ('USA', 'United States'),
        ('CAN', 'Canada'),
        ('UK', 'United Kingdom'),
    ], blank=True, null=True)

    def __str__(self):
        return self.name
