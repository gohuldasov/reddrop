from django.db import models
from django.contrib.auth.models import AbstractUser
from random import randint

class User(AbstractUser):

    phone = models.CharField(max_length=15,unique=False)

    is_verified = models.BooleanField(default=False)

    otp = models.CharField(max_length=10,null=True)

    def get_otp(self):

        self.otp = str(randint(1000,9999))
        
        self.save()




class BloodDonation(models.Model):

    BLOOD_TYPE_OPTIONS=[
        ("A+ve","A+ve"),
        ("A-ve","A-ve"),
        ("B+ve","B+ve"),
        ("B-ve","B-ve"),
        ("O+ve","O+ve"),
        ("O-ve","O-ve"),
        ("AB+ve","AB+ve"),
        ("AB-ve","AB-ve"),
    ]

    donor = models.ForeignKey(User,on_delete=models.CASCADE)

    disease = models.CharField(max_length=100,default="Nothing")

    age = models.PositiveIntegerField()

    gender = models.CharField(max_length=10)

    address = models.CharField(max_length=100)


    bloodgroup = models.CharField(max_length=10,choices=BLOOD_TYPE_OPTIONS,default="O+ve")

    unit = models.PositiveIntegerField(default=0)

    status = models.CharField(max_length=20,default="pending")

    donation_date = models.DateField(auto_now=True)

    # image= models.ImageField(upload_to='image',null=True,blank=True)

   
class BloodRequest(models.Model):
    
    request_by = models.ForeignKey(User,null=True,on_delete=models.CASCADE)
    
    patient_name = models.CharField(max_length=30)
    
    patient_age = models.PositiveIntegerField()

    gender = models.CharField(max_length=10)
    
    reason = models.CharField(max_length=500)
    
    bloodgroup = models.CharField(max_length=10)
    
    unit = models.PositiveIntegerField(default=0)
    
    status = models.CharField(max_length=20,default="Pending")
    
    date = models.DateField(auto_now=True)
    

class Stock(models.Model):

    BLOOD_TYPE_OPTIONS=[
        ("A+ve","A+ve"),
        ("A-ve","A-ve"),
        ("B+ve","B+ve"),
        ("B-ve","B-ve"),
        ("O+ve","O+ve"),
        ("O-ve","O-ve"),
        ("AB+ve","AB+ve"),
        ("AB-ve","AB-ve"),
    ]
    
    
    bloodgroup = models.CharField(max_length=10,choices=BLOOD_TYPE_OPTIONS,default="O+ve")
    
    unit = models.PositiveIntegerField(default=0)
    
    def __str__(self):
        
        return self.bloodgroup








