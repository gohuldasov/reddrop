from django.contrib import admin
from bloodapp.models import User,BloodDonation,BloodRequest,Stock
# Register your models here.

admin.site.register(User)
admin.site.register(BloodDonation)  
admin.site.register(BloodRequest) 
admin.site.register(Stock) 