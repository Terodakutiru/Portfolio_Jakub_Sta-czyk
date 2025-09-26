from django.contrib import admin
from . import models

models_list = [models.JSCity, models.JSClinic, models.JSTypeUser, models.User, models.JSSpecialization,models.JSContact]

admin.site.register(models_list)

