from django.db import models
from django.contrib.auth.models import AbstractUser

class JSCity(models.Model):
    name = models.CharField(max_length=100, verbose_name="Miasto")
    people = models.IntegerField(verbose_name='Liczba ludności', blank=True, null=True)
    is_active = models.BooleanField(default= True, verbose_name='Czy miasto jest aktywne?')

    def get_active_clinic(self):
        return self.clinics.filter(is_active=True)

    def __str__(self):
        return self.name + ' - ' + str(self.is_active)

class JSClinic(models.Model):
    name = models.CharField(max_length=100, verbose_name="Nazwa kliniki")
    city = models.ForeignKey(JSCity, on_delete = models.PROTECT, verbose_name='Miasto', related_name='clinics')
    phone = models.CharField(max_length=20, verbose_name='Telefon')
    address = models.CharField(max_length=100, verbose_name='Adres')
    specialization = models.ManyToManyField('JSSpecialization', verbose_name= "Dostępne specjalizacje", related_name='clinics')
    is_active = models.BooleanField(default= True, verbose_name='Czy klinika jest aktywna')
    logo = models.ImageField(upload_to='logos/', blank=True, null=True, verbose_name='Logo przychodni')

    def __str__(self):
        return self.name + ' - ' + str(self.is_active)

class JSTypeUser(models.Model):
    name = models.CharField(max_length=100, verbose_name='Typ użytkownika')
    is_active = models.BooleanField(verbose_name='Czy typ użytkownika jest aktywny?',default=True)
    def __str__(self):
        return self.name + ' - ' + str(self.is_active) + str(self.id)

class User(AbstractUser):
    type_user = models.ForeignKey(JSTypeUser, on_delete=models.PROTECT, verbose_name='Typ użytkownika', related_name='users', blank= True, null=True)
    clinic = models.ForeignKey(JSClinic, on_delete=models.PROTECT, verbose_name='Klinika', related_name='users', blank= True, null=True)


    def __str__(self):
        return self.first_name + ' ' + self.last_name

class JSSpecialization(models.Model):
    name = models.CharField(max_length=100, verbose_name='Nazwa specjalizacji')
    desc = models.CharField(max_length=10000, verbose_name='Opis specjalizacji',blank = True, null = True)
    is_active = models.BooleanField(verbose_name='Czy specjalizacja dostępna?', default=True)
    def __str__(self):
        return self.name + ' - ' + str(self.is_active)



class JSContact(models.Model):
    name = models.CharField(max_length=100, verbose_name="Tytuł")
    mail = models.EmailField(verbose_name="Adres Email")
    message = models.TextField(verbose_name="Treść")
    data_zapytania = models.DateTimeField(auto_now_add=True, verbose_name='Data zapytania')
