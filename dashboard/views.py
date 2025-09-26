from django.http import JsonResponse
from djangoProject.models import User
from .models import JSRezervation
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
#Create your views here.
@login_required
def js_main_view(request):
    return render(request, 'main_dash.html')

@login_required
def js_settings_view(request):
    return render(request, 'main_dash.html')

@login_required
def js_reservation_view(request):
    lista_specjalistow = User.objects.filter(type_user=3)
    return render(request, 'reserv-dash.html',{'lista_specjalistow':lista_specjalistow})
