from django.shortcuts import render
from .models import Login
from django.http import HttpResponse
from .forms import LoginForm


# Create your views here.

def index(request):
    #return HttpResponse("Hello, world. You're at the pages index.")
    context = {'name' : 'haythem'}
    return render(request, "pages/index.html", context)

def details(request):
    #return HttpResponse("Hello, world. You're at the pages details.")
    context = {'name' : 'haythem'}
    return render(request, "pages/details.html", context)

def login(request):
    if request.method == 'POST':
        dataForm = LoginForm(request.POST)
        if dataForm.is_valid():
            data = dataForm.save(commit=False)
            data.save()
            return HttpResponse("Login saved")
        #username = request.POST.get('username')
        #password = request.POST.get('password')
        
        # S'assurer que les champs ne sont pas vides avant de sauvegarder
        #if username and password:
        #    data = Login(username=username, password=password)
        #    data.save()

    context = {
        'lf' : LoginForm
    }
    return render(request, "pages/login.html", context)
