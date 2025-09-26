from django.db import models
from djangoProject.models import User, JSClinic

# Create your models here.
class JSRezervation(models.Model):
    pacjent = models.ForeignKey(User, on_delete=models.PROTECT, verbose_name="Pacjent", related_name="Rezervations")
    specjalista = models.ForeignKey(User, on_delete=models.PROTECT, verbose_name= "Specjalista", related_name= "Rezervation_doc")
    klinika = models.ForeignKey(JSClinic, on_delete=models.PROTECT, verbose_name = "Klinika", related_name="Rezervations")
    data_rezerwacji = models.DateTimeField(auto_now_add=True, verbose_name='Data rezerwacji')
    termin_wizyty = models.CharField(max_length=8, blank=True, null=True, verbose_name='Termin wizyty')
    godzina_wizyty = models.IntegerField(blank=True, null=True, verbose_name='Godzina wizyty')

    def __str__(self):
        return self.pacjent.username + self.klinika.name + ' - ' + str(self.termin_wizyty)