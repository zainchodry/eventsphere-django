from django.shortcuts import render, redirect
from django.views import View
from . models import *
from . forms import *
from django.contrib.auth import logout as auth_logout
from django.contrib import messages




class Register(View):
    def get(self, request):
        form = RegisterForm()
        context = {
            "form":form
        }
        return render(request, "register.html", context)
    

    def post(self, request):
        if request.method == 'POST':
            form = RegisterForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect('login')
        else:
            form = RegisterForm()
        return render(request, "register.html", {"form":form})
    



def logout(request):
    auth_logout(request)
    messages.success(request, "You LogOut successfully")
    return redirect('login')