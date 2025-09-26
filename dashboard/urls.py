
from django.contrib import admin
from django.urls import path, include
from django.contrib import admin
from django.urls import path
from . import views
from django.contrib import admin
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('main_dash/', views.js_main_view, name='js_main_view'),
    path('reserv-dash/', views.js_reservation_view, name='js_reservation_view')
]


