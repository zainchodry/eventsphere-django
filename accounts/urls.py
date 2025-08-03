from django.urls import path
from . views import *
from django.contrib.auth import views as auth_views
from . forms import *

urlpatterns = [
    path('register', Register.as_view(), name='register'),
    path('accounts/login/', auth_views.LoginView.as_view(template_name = 'login.html', authentication_form = LoginForm), name = 'login'),
    path('logout', logout, name = 'logout')
    
]
