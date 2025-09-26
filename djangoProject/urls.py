"""
URL configuration for djangoProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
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
    path('admin/', admin.site.urls),
    path('',views.js_main_views,name="js_main_views"),
    path('contact/',views.js_contact, name='js_contact'),
    path('login/', views.js_login_page, name='js_login_page'),
    path('logout/', views.js_logout, name='js_logout'),
    path('dashboard/', include('dashboard.urls')),
    path('clinics_page/', views.js_clinics_list_view, name='js_clinic'),
    path('clinics/clinic_id=<int:clinic_id>', views.js_clinic_view, name='js_clinic_view')
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)



