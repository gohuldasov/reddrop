import os
from django.shortcuts import render,redirect
from django.views.generic import View
from django.db.models import Sum
from bloodapp.forms import SignInForm,SignUpForm,OtpVerifyForm,BloodDonationForm,BloodRequestForm,BloodStockForm
from django.contrib.auth import login,logout,authenticate
from twilio.rest import Client
from bloodapp.models import User,BloodDonation,BloodRequest,Stock
from django.contrib import messages
from bloodapp.decorators import signin_required
from django.contrib.auth.decorators import login_required
from datetime import timedelta
from django.utils.decorators import method_decorator
from django.utils.timezone import now

TWILIO_ACCOUNT_SID = os.environ.get("TWILIO_ACCOUNT_SID", "")
TWILIO_ACCOUNT_SECRET = os.environ.get("TWILIO_AUTH_TOKEN", "")
TWILIO_PHONE_NUMBER = os.environ.get("TWILIO_PHONE_NUMBER", "+12292645797")


def send_otp_phone(user_object):
    
    user_object.get_otp()

    account_sid = TWILIO_ACCOUNT_SID
    auth_token = TWILIO_ACCOUNT_SECRET
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        from_=TWILIO_PHONE_NUMBER,
        body=user_object.otp ,
        to='+917356560784'
    )
    print(message.sid)


def send_notification():
    
    

    account_sid = TWILIO_ACCOUNT_SID
    auth_token = TWILIO_ACCOUNT_SECRET
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        from_=TWILIO_PHONE_NUMBER,
        body='your blood request has been approved' ,
        to='+917356560784'
    )
    print(message.sid)


class SignUpView(View):

    template_name = 'register.html'

    form_class = SignUpForm

    def get(self,request,*args,**kwargs):

        form_instance = self.form_class()

        return render(request,self.template_name,{"form":form_instance})
    
    def post(self,request,*args,**kwargs):

        form_instance=self.form_class(request.POST)

        if form_instance.is_valid():

            user_instance=form_instance.save(commit=False)

            user_instance.is_active=False

            user_instance.save()

            send_otp_phone(user_instance)

            messages.info(request,"We have sent an OTP to your registered mobile number")

            return redirect("otpverify")
        else:
            return render(request,self.template_name,{"form":form_instance})

class VerifyOtpView(View):

    template_name= "verify_otp.html"
 
    form_class= OtpVerifyForm

    def get(self,request,*args,**kwargs):

        form_instance=self.form_class()

        return render(request,self.template_name,{"form":form_instance})

    def post(self,request,*args,**kwargs):

        otp = request.POST.get("otp")

        try:

            user_object=User.objects.get(otp=otp)

            user_object.is_active=True

            user_object.is_verified=True
            
            user_object.otp=None

            user_object.save()

            messages.info(request,"registration successful")

            return redirect("signin")
             
        except:
            
            print("Invalid OTP")

            return redirect("otpverify")
        
class SignInView(View):

    template_name = "signin.html"

    form_class = SignInForm

    def get(self,request,*args,**kwargs):

        form_instance = self.form_class()

        return render(request,self.template_name,{"form":form_instance})
    
    def post(self,request,*args,**kwargs):
        
        form_instance = self.form_class(request.POST)
        
        if form_instance.is_valid():
            
            uname = form_instance.cleaned_data.get('username')
            
            pwd = form_instance.cleaned_data.get('password')
            
            user_object = authenticate(request,username=uname,password=pwd)
            
            if user_object and user_object.is_superuser:
                
                login(request,user_object)

                return redirect('admincustompage')
            
            elif user_object:

                login(request,user_object)

                return redirect('userindex')
            else:
                messages.error(request,"Invalid credentials")
                return redirect('signin')
                    
        return render(request,self.template_name,{'form':form_instance})


@method_decorator(login_required(login_url='signin'), name='dispatch')   
class UserIndexView(View):

    template_name = "userpage.html"

    def get(self,request,*args,**kwargs):

        return render(request,self.template_name)
    

class IndexView(View):

    template_name = "index.html"

    def get(self,request,*args,**kwargs):

        return render(request,self.template_name)


class admincustom(View):

    template_name = "admin_custom_home.html"

    def get(self,request,*args,**kwargs):

        dict={
        "A+ve":Stock.objects.filter(bloodgroup="A+ve").get().unit,
        "A-ve":Stock.objects.filter(bloodgroup="A-ve").get().unit,
        "B+ve":Stock.objects.filter(bloodgroup="B+ve").get().unit,
        "B-ve":Stock.objects.filter(bloodgroup="B-ve").get().unit,
        "AB+ve":Stock.objects.filter(bloodgroup="AB+ve").get().unit,
        "AB-ve":Stock.objects.filter(bloodgroup="AB-ve").get().unit,
        "O+ve":Stock.objects.filter(bloodgroup="O+ve").get().unit,
        "O-ve":Stock.objects.filter(bloodgroup="O-ve").get().unit,
        }

        donor=BloodDonation.objects.filter(status="Approved").count()
        requests=BloodRequest.objects.filter(status="Approved").count()
        total=Stock.objects.aggregate(Sum('unit')).get('unit__sum')

        return render(request,self.template_name,{"data":dict,"donor":donor,"requests":requests,"total":total})
    


    

class SignOutView(View):
    
    def get(self,request,*args,**kwargs):
        
        logout(request)
        
        return redirect('index')
    

@method_decorator(signin_required,name="dispatch")
class DonationView(View):

    template_name = "donor.html"

    form_class = BloodDonationForm

    def get(self,request,*args,**kwargs):

        form_instance = self.form_class()

        options = BloodDonation.BLOOD_TYPE_OPTIONS

        return render(request,self.template_name,{"form":form_instance,"options":options})
    
    def post(self,request,*args,**kwargs):

        form_instance = self.form_class(request.POST,files=request.FILES)

        donor= BloodDonation.objects.filter(donor=request.user,status="Approved").order_by("donation_date").first()
        
        if donor:

            time_diff = now().date() - donor.donation_date

            if time_diff < timedelta(days=3):

                messages.error(request,"You have already donated blood ,you can donate blood after 3 months")
                
                return redirect("donationhistory")
            
            else:
                
                if form_instance.is_valid():

                    form_instance.instance.donor=request.user

                    form_instance.save()

                    messages.success(request,"blood donation request submitted successfully")

                    return redirect("donationhistory")
                
                return render(request,self.template_name,{"form":form_instance})


        elif form_instance.is_valid():


            form_instance.instance.donor=request.user

            form_instance.save()

            messages.success(request,"blood donation request submitted successfully")

            return redirect("donationhistory")

        return render(request,self.template_name,{"form":form_instance})
    
    
@method_decorator(signin_required,name="dispatch")
class BloodRequestView(View):

    template_name = "request.html"

    form_class = BloodRequestForm

    def get(self,request,*args,**kwargs):

        form_instance = self.form_class()

        options = BloodDonation.BLOOD_TYPE_OPTIONS

        return render(request,self.template_name,{"form":form_instance,"options":options})
    
    def post(self,request,*args,**kwargs):

        form_instance = self.form_class(request.POST)

        if form_instance.is_valid():

            form_instance.instance.request_by=request.user

            form_instance.save()

            messages.success(request,"blood request submitted successfully")

            return redirect("requesthistory")

        return render(request,self.template_name,{"form":form_instance})




    
@method_decorator(signin_required,name="dispatch")   
class BloodDonationHistoryView(View):

    templatename = "donationview.html"

    def get(self,request,*args,**kwargs):

        history = BloodDonation.objects.filter(donor=request.user)

        return render(request,self.templatename,{"data":history})
    



@method_decorator(signin_required,name="dispatch")
class AdminBloodDonationHistoryView(View):

    template_name="admindonationview.html"

    def get(self,request,*args,**kwargs):

        history = BloodDonation.objects.all()

        return render(request,self.template_name,{"data":history})
    


@method_decorator(signin_required,name="dispatch")
class BloodRequestHistoryView(View):

    template_name = "requestview.html"

    def get(self,request,*args,**kwargs):

        history = BloodRequest.objects.filter(request_by=request.user)

        return render(request,self.template_name,{"data":history})
    
    

    
@method_decorator(signin_required,name="dispatch")
class AdminBloodRequestHistoryView(View):

    template_name = "adminrequestview.html"

    def get(self,request,*args,**kwargs):

        history = BloodRequest.objects.all()

        return render(request,self.template_name,{"data":history})
    

    
@method_decorator(signin_required,name="dispatch")
class DonationAcceptView(View):
      

    def get(self,request,*args,**kwargs):

        id=kwargs.get('pk')

        donation_obj=BloodDonation.objects.get(id=id)

        donation_obj.status="Approved"

        donation_obj.save()

        if Stock.objects.filter(bloodgroup=donation_obj.bloodgroup).exists():
            
            stock_obj=Stock.objects.get(bloodgroup=donation_obj.bloodgroup)
            
            stock_obj.unit+=donation_obj.unit
            
            stock_obj.save()
        else:

            Stock.objects.create(bloodgroup=donation_obj.bloodgroup,unit=donation_obj.unit)

        return redirect("admindonationhistory")
    


@method_decorator(signin_required,name="dispatch")
class DonationRejectView(View):
      

    def get(self,request,*args,**kwargs):

        id=kwargs.get('pk')

        donation_obj=BloodDonation.objects.get(id=id)

        donation_obj.status="Rejected"

        donation_obj.save()

        return redirect("admindonationhistory")
    



@method_decorator(signin_required,name="dispatch")
class RequestAcceptView(View):
      

    def get(self,request,*args,**kwargs):

        id=kwargs.get('pk')

        request_obj=BloodRequest.objects.get(id=id)

        stock_obj=Stock.objects.get(bloodgroup=request_obj.bloodgroup)

        if stock_obj.unit>=request_obj.unit:

            stock_obj.unit-=request_obj.unit

            stock_obj.save()

            request_obj.status="Approved"

            request_obj.save()

            send_notification()
        else:

            messages.error(request,"Insufficient blood stock")

        return redirect("adminrequesthistory")




@method_decorator(signin_required,name="dispatch")
class RequestRejectView(View):
      

    def get(self,request,*args,**kwargs):

        id=kwargs.get('pk')

        request_obj=BloodRequest.objects.get(id=id)

        request_obj.status="Rejected"

        request_obj.save()

        return redirect("adminrequesthistory")
    



@method_decorator(signin_required,name="dispatch")
class StorageView(View):

    template_name="bloodstock.html"

    def get(self,request,*args,**kwargs):

       
        dict={
        "A+ve":Stock.objects.filter(bloodgroup="A+ve").get().unit,
        "A-ve":Stock.objects.filter(bloodgroup="A-ve").get().unit,
        "B+ve":Stock.objects.filter(bloodgroup="B+ve").get().unit,
        "B-ve":Stock.objects.filter(bloodgroup="B-ve").get().unit,
        "AB+ve":Stock.objects.filter(bloodgroup="AB+ve").get().unit,
        "AB-ve":Stock.objects.filter(bloodgroup="AB-ve").get().unit,
        "O+ve":Stock.objects.filter(bloodgroup="O+ve").get().unit,
        "O-ve":Stock.objects.filter(bloodgroup="O-ve").get().unit,
        }

        donor=BloodDonation.objects.filter(status="Approved").count()
        requests=BloodRequest.objects.filter(status="Approved").count()
        total=Stock.objects.aggregate(Sum('unit')).get('unit__sum')
        
        return render(request,self.template_name,{"data":dict,"donor":donor,"requests":requests,"total":total})
    
    


@method_decorator(signin_required,name="dispatch")    
class AdminBloodAdd(View):

    template_name="adminbloodadd.html"

    form_class=BloodStockForm

    def get(self,request,*args,**kwargs):

       

        form_instance=self.form_class()

        return render(request,self.template_name,{"form":form_instance})
    
    def post(self,request,*args,**kwargs):

        form_instance=self.form_class(request.POST)

        if form_instance.is_valid():

            if Stock.objects.filter(bloodgroup=form_instance.cleaned_data.get('bloodgroup')).exists():
                
                stock_obj=Stock.objects.filter(bloodgroup=form_instance.cleaned_data.get('bloodgroup')).get()
                
                stock_obj.unit+=form_instance.cleaned_data.get('unit')
                
                stock_obj.save()

                messages.success(request,"Blood stock updated successfully")
            else:
                Stock.objects.create(bloodgroup=form_instance.cleaned_data.get('bloodgroup'),unit=form_instance.cleaned_data.get('unit'))
                
                messages.success(request,"Blood stock updated successfully")

            return redirect("adminbloodadd")

        return render(request,self.template_name,{"form":form_instance})
    



class OpositiveView(View):

    template_name = "opositive.html"

    def get(self,request,*args,**kwargs):

        return render(request,self.template_name)
    



class OnegativeView(View):

    template_name = "onegative.html"

    def get(self,request,*args,**kwargs):

        return render(request,self.template_name)
    


class ApositiveView(View):

    template_name = "apositive.html"

    def get(self,request,*args,**kwargs):

        return render(request,self.template_name)
    


class AnegativeView(View):

    template_name = "anegative.html"

    def get(self,request,*args,**kwargs):

        return render(request,self.template_name)
    


class BpositiveView(View):

    template_name = "bpositive.html"

    def get(self,request,*args,**kwargs):

        return render(request,self.template_name)



class BnegativeView(View):

    template_name = "bnegative.html"

    def get(self,request,*args,**kwargs):

        return render(request,self.template_name)
    


class ABpositiveView(View):

    template_name = "abpositive.html"

    def get(self,request,*args,**kwargs):

        return render(request,self.template_name)
    


class ABnegativeView(View):

    template_name = "abnegative.html"

    def get(self,request,*args,**kwargs):

        return render(request,self.template_name)



class BloodTypeView(View):

    template_name = "bloodtype.html"

    def get(self,request,*args,**kwargs):

        return render(request,self.template_name)
    





    







    


    
    


    
