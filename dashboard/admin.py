from django.contrib import admin
from . import models
# Register your models here.
list_models = [models.JSRezervation]
admin.site.register(list_models)