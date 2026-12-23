"""
URL configuration for bloodbank project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from bloodapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/',views.SignUpView.as_view(),name="register"),
    path('signin/',views.SignInView.as_view(),name="signin"),
    path('otp/verify/',views.VerifyOtpView.as_view(),name="otpverify"),
    path('userindex/',views.UserIndexView.as_view(),name="userindex"),
    path('signout/',views.SignOutView.as_view(),name="signout"),
    path('blooddonation/',views.DonationView.as_view(),name="donation"),
    path('bloodrequest/',views.BloodRequestView.as_view(),name="request"),
    path('donationhistory/',views.BloodDonationHistoryView.as_view(),name="donationhistory"),
    path('admindonationhistory/',views.AdminBloodDonationHistoryView.as_view(),name="admindonationhistory"),
    path('requesthistory/',views.BloodRequestHistoryView.as_view(),name="requesthistory"),
    path('adminrequesthistory/',views.AdminBloodRequestHistoryView.as_view(),name="adminrequesthistory"),
    path('donationaccept/<int:pk>',views.DonationAcceptView.as_view(),name="donationaccept"),
    path('donationreject/<int:pk>',views.DonationRejectView.as_view(),name="donationreject"),
    path('requestaccept/<int:pk>',views.RequestAcceptView.as_view(),name="requestaccept"),
    path('requestreject/<int:pk>',views.RequestRejectView.as_view(),name="requestreject"),
    path('bloodstockview/',views.StorageView.as_view(),name="bloodstockview"),
    path('adminbloodadd/',views.AdminBloodAdd.as_view(),name="adminbloodadd"),
    path('admincustompage/',views.admincustom.as_view(),name="admincustompage"),
    path('opositive/',views.OpositiveView.as_view(),name="opositive"),
    path('onegative/',views.OnegativeView.as_view(),name="onegative"),
    path('apositive/',views.ApositiveView.as_view(),name="apositive"),
    path('anegative/',views.AnegativeView.as_view(),name="anegative"),
    path('bpositive/',views.BpositiveView.as_view(),name="bpositive"),
    path('bnegative/',views.BnegativeView.as_view(),name="bnegative"),
    path('abpositive/',views.ABpositiveView.as_view(),name="abpositive"),
    path('abnegative/',views.ABnegativeView.as_view(),name="abnegative"),
    path('bloodtype/',views.BloodTypeView.as_view(),name="bloodtype"),
    path('',views.IndexView.as_view(),name="index"),
   

    



] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)