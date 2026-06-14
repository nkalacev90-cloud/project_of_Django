
from django.shortcuts import render, redirect;
from django.http import HttpResponse;
from django.http import JsonResponse;
from firstapp.models import UserOfRefrigerator;
from django.contrib.auth.forms import UserCreationForm;
from django.contrib.auth.forms import AuthenticationForm;
from django.contrib.auth import login;
import psycopg2

# Create your views here
person1 = 0

def home(request):
    #UserOfRefrigerator.objects.all().delete()

    conn = psycopg2.connect(
    database="refrigerator_online",
    user="postgres",
    password="dihshfeyfqwyg$XDLBJ901",
    host="localhost",
    port="5432"
    )
    cur = conn.cursor()
    person1 = UserOfRefrigerator.objects.all()
    if request.method == 'POST':
        name = request.POST.get('input1')
        foto = request.POST.get('input2')
        cur.execute(
            "INSERT INTO objects(name_object, img_object) VALUES(%s, %s)",
            (name, foto)
        )
        conn.commit()
        return redirect("home")
    elif request.method == 'GET':
        cur.execute("SELECT * FROM objects")
        objects = cur.fetchall()
        cur.execute("SELECT * FROM refrigerators")
        bd = cur.fetchall()
        return render (request, 'form.html', {'Objects': objects, 'users':person1, 'Bd':bd})

def register(request):
    conn = psycopg2.connect(
    database="refrigerator_online",
    user="postgres",
    password="dihshfeyfqwyg$XDLBJ901",
    host="localhost",
    port="5432"
    )
    cur = conn.cursor()
    if request.method == 'POST':
        name = request.POST.get('name1')
        password = request.POST.get('password1')
        person = UserOfRefrigerator(name_of_refrigerator = name, pasword_of_refrigerator = password)
        person.save()
        cur.execute(
        "INSERT INTO refrigerators (name_refrigerator, password_refrigerator) VALUES (%s, %s)",
        (name, password)
        )
        conn.commit()
        return redirect('home')
    elif request.method == 'GET':
        return render(request, 'register.html')
    
def login(request):
    conn = psycopg2.connect(
    database="refrigerator_online",
    user="postgres",
    password="dihshfeyfqwyg$XDLBJ901",
    host="localhost",
    port="5432"
    )
    cur = conn.cursor()
    if request.method == 'POST':
        name = request.POST.get('name1')
        password = request.POST.get('password1')
        person = UserOfRefrigerator.objects.get(name_of_refrigerator = name)
        if person.pasword_of_refrigerator == password:
            cur.execute("SELECT * FROM refrigerators WHERE name_refrigerator = %s",
                (name,)
            )
            global person1
            person1 = (cur.fetchall())[0][0]
            return redirect ('fridge')
        
    elif request.method == 'GET':
        return render(request, 'login.html')


def fridge(request):
    conn = psycopg2.connect(
    database="refrigerator_online",
    user="postgres",
    password="dihshfeyfqwyg$XDLBJ901",
    host="localhost",
    port="5432"
    )
    cur = conn.cursor()
    global person1
    if request.method == 'POST':
        name = request.POST.get('input1')
        rt = request.POST.get('input2')
        dt = request.POST.get('input3')
        cur.execute(f"UPDATE {rt} SET {dt} = %s WHERE id_shelve_of_refrigerator = %s",
            (name, person1)
        )
        conn.commit()
        return redirect("fridge")

    elif request.method == 'GET':
        cur.execute("SELECT first_object, second_object, third_object, fourth_object FROM first_shelves_of_refrigerators WHERE id_shelve_of_refrigerator = %s",
            (person1,))
        dataa1 = cur.fetchall()
        cur.execute("SELECT first_object, second_object, third_object, fourth_object FROM second_shelves_of_refrigerators WHERE id_shelve_of_refrigerator = %s",
            (person1,))
        dataa2 = cur.fetchall()
        cur.execute("SELECT first_object, second_object, third_object, fourth_object FROM third_shelves_of_refrigerators WHERE id_shelve_of_refrigerator = %s",
            (person1,))
        dataa3 = cur.fetchall()
        cur.execute("SELECT first_object, second_object, third_object, fourth_object FROM fourth_shelves_of_refrigerators WHERE id_shelve_of_refrigerator = %s",
            (person1,))
        dataa4 = cur.fetchall()
        cur.execute("SELECT * FROM objects")
        objects1 = cur.fetchall()

    return render(request, 'fridge.html', {'data1':dataa1, 'data2':dataa2, 'data3':dataa3,'data4':dataa4, 'Objects':objects1 })
    
    
    