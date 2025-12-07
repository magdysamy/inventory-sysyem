from django.shortcuts import render , redirect
from .forms import *
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth import update_session_auth_hash
# Create your views here.
def register(request):  # sourcery skip: extract-method
    form = Registerform()
    if request.user.is_authenticated:
         messages.warning(request,'you are ready login')
         return redirect('home')
    if request.POST:
         form=Registerform(request.POST)
         if form.is_valid():
            new_user=form.save()
            username=form.cleaned_data['username']
            password=form.cleaned_data['password1']

            new_user=authenticate(request,username=username,password=password)
            login(request,new_user)
            messages.success(request,'you are ready login')
            return redirect('home')
    return render(request,'register.html',{'form':form})



def user_login(request):  # sourcery skip: use-named-expression
    if request.user.is_authenticated:
        messages.warning(request, 'You are already logged in.')
        return redirect('home')

    form = logform(request.POST or None)

    if request.method == "POST" and form.is_valid():
        username = form.cleaned_data['username']
        password = form.cleaned_data['password']

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, 'Login successful!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'login.html', {'form': form})


def user_logout(request):
    logout(request)
    messages.warning(request,'log out done')
    return redirect('login')


def change_password(request):
    if not request.user.is_authenticated:
        return redirect("login")

    if request.method == "POST":
        form = chagepassform(user=request.user, data=request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, "Password changed successfully")
            return redirect("home")
    else:
        form = chagepassform(user=request.user)

    return render(request, "change-pass.html", {"form": form})




