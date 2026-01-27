from django.urls import path

from .import views

urlpatterns = [
    
    path('admin-login/',views.AdminLoginView.as_view(),name='admin-login'),
    
    path('logout/',views.LogoutView.as_view(),name='logout'),
    
    path('user-login/',views.UserLoginView.as_view(),name='user-login'),
    
    path('otp/',views.PhoneOTPView.as_view(),name='phone-otp'),
    
    path('signup/',views.SignupView.as_view(),name='signup'),
    
    path('signup-otp-verify/',views.SignupOTPVerifyView.as_view(),name='signup-otp-verify'),
    
    path('add-user-name/',views.UserNameView.as_view(),name='add-user-name'),
]
