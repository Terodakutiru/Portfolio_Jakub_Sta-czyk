from django.shortcuts import render, redirect
from .models import JSCity
from .models import JSClinic
from .models import JSSpecialization
from .models import JSContact
from .models import User
from django.contrib.auth import authenticate
from django.contrib.auth import login
from django.contrib.auth import logout
#template main view
def js_main_views(request):
    list_city = JSCity.objects.filter(is_active=True)
    list_clinic = JSClinic.objects.filter(is_active=True)
    return render(request, 'main_page.html', {'html_list_city': list_city, 'html_list_clinic':list_clinic})

def js_login_page(request):
    if request.method == 'POST':
        username = request.POST.get('login')
        print(username)
        password = request.POST.get('password')
        print(password)
        user = authenticate(request, username=username, password=password)
        print(user)
        if user:
            login(request, user)
            return redirect('/dashboard/main_dash/')
        else:
            return render(request, 'login_page.html', {'html_error': 'Niepoprawne dane logowania'})
    else:
        return render(request, 'login_page.html')

def js_logout(request):
    logout(request)
    return render(request, 'main_page.html')

def js_clinic_view(request, clinic_id):
    clinic = JSClinic.objects.get(id=clinic_id)
    specialists = User.objects.filter(clinic_id=clinic_id, is_active=True, type_user_id=3)
    list_specializations = JSSpecialization.objects.filter(is_active=True, clinics__id=clinic_id)
    return render(request, 'id_clinic_page.html', {'html_clinic': clinic, 'html_specialists': specialists, 'html_list_specialization': list_specializations})

def js_clinics_list_view(request):
    list_city = JSCity.objects.filter(is_active=True)
    list_clinic = JSClinic.objects.filter(is_active=True)
    list_specialists = User.objects.filter(is_active=True, type_user_id=3)
    return render(request, 'clinics_page.html',{'html_list_city': list_city, 'html_list_clinic': list_clinic, 'html_list_specialist': list_specialists})

def js_contact(request):
    if request.method == "POST":
        email = request.POST.get('email')
        tytul = request.POST.get('title')
        tresc = request.POST.get('content')

        contact = JSContact.objects.create(
            name=tytul,
            mail=email,
            message=tresc
        )
        contact.save()
        return redirect("js_contact")
    return render(request,'contact.html')