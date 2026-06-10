
from django.shortcuts import render, redirect;
from django.http import HttpResponse;
from django.http import JsonResponse;
from firstapp.models import UserOfRefrigerator;
from django.contrib.auth.forms import UserCreationForm;
from django.contrib.auth.forms import AuthenticationForm;
from django.contrib.auth import login;
import psycopg2
# Create your views here.


def f(request):
    #event = UserOfRefrigerator.objects.create()
    event1 = UserOfRefrigerator.objects.all()
    
    return render(request, 'form.html', {'events': event1})


def registration(request):
    if request.method == 'POST':
        name = request.POST.get('name1')
        password = request.POST.get('password1')
        person = UserOfRefrigerator(name_of_refrigerator = name, pasword_of_refrigerator = password)
        person.save()
        return redirect('login')
    elif request.method == 'GET':
        return render(request, 'register.html')

def user_login(request):
    if request.method == 'POST':
        name = request.POST.get('name1')
        password = request.POST.get('password1')
        person = UserOfRefrigerator.objects.get(name_of_refrigerator = name)
        if person.pasword_of_refrigerator == password:
            login(request, person)
            return redirect ('')
        
    elif request.method == 'GET':
        return render(request, 'login.html')
def fridge(request):
    person = request.person
    return render(request, 'fridge.html')