from django.shortcuts import redirect, render


from .models import StudentProfiles
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout
from django.contrib.auth.decorators import login_required
# Create your views here.


def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        confirmpassword = request.POST['confirmpassword']
        if password == confirmpassword:
            User.objects.create_user(username=username, password=password)
            return redirect('user_login')
    return render(request, 'user_register.html')
          
          
def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('home')
    return render(request, 'user_login.html')  

def dashboard(request):
    if request.user.is_authenticated:
        return render(request, 'dashboard.html')
    return render(request, 'dashboard.html')


def home(request):
    return render(request, 'home.html')