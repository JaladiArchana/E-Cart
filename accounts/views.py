from django.shortcuts import render, redirect
from django.http import HttpResponse
from .forms import RegisterForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout

def registeruser(request):

    if request.method == 'GET':
        emptyform = RegisterForm()
        return render(request, 'accounts/register.html', {'form': emptyform})

    elif request.method == 'POST':
        dataform = RegisterForm(request.POST)

        if dataform.is_valid():

            uname = dataform.cleaned_data['username']
            email = dataform.cleaned_data['email']
            pwd = dataform.cleaned_data['password']
            cpwd = dataform.cleaned_data['confirm_password']

            if pwd != cpwd:
                dataform.add_error('confirm_password', 'Passwords do not match')
                return render(request, 'accounts/register.html', {'form': dataform})

            if User.objects.filter(username=uname).exists():
                dataform.add_error('username', 'Username already exists')
                return render(request, 'accounts/register.html', {'form': dataform})

            User.objects.create_user(
                username=uname,
                email=email,
                password=pwd
            )

            return redirect('login')

        else:
            return render(request, 'accounts/register.html', {'form': dataform})

    return HttpResponse('Invalid request')


def loginuser(request):
    if request.method=='GET':
        return render(request, 'accounts/login.html')
    if request.method=='POST':
        uname=request.POST['uname']
        pwd=request.POST['pwd']

        uobj=authenticate(request,username=uname, password=pwd)
        if uobj is None:
            return redirect('login')
        else:
            login(request, user=uobj)
            return redirect('home')


def logoutuser(request):  
    logout(request)
    return redirect('login')