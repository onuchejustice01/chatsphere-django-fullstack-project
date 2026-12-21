from django.shortcuts import render, redirect
from django.contrib.auth.models import User, auth
from django.contrib import messages

# Create your views here.


def index(request):
  return render(request, 'index.html')

def register(request):
    if request.method == 'POST':
          username = request.POST['username']
          email = request.POST['email']
          password = request.POST['password']
          confirm_password = request.POST['confirm_password']

          if password == confirm_password:  
            if  User.objects.filter(username=username).exists():
                  messages.info(request,'email already in use')
                  return redirect('register')
            elif User.objects.filter(password = password).exists():
                messages.info(request,'password already in use')
                return redirect('register')
            else:
                User.objects.create_user(username=username, email=email, password=password)
                messages.success(request, 'Account created successfully. Please log in.')
                return redirect('login')
                
                return redirect('login')
          else:
              messages.info(request, 'password do not match')
              return redirect('register')
    else:
        return render(request, 'register.html')
        
          
          
             
          