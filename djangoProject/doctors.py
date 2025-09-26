import os
from django import setup

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'djangoProject.settings')
setup()

from djangoProject.models import JSClinic, User
from faker import Faker



fake = Faker()

# create doctors

for clinic in JSClinic.objects.all():
    for i in range(4):
        user = User.objects.create_user(
            password='password',
            last_login=fake.date_time(),
            is_superuser=False,
            username=fake.user_name(),
            first_name=fake.first_name(),
            last_name=fake.last_name(),
            email=fake.email(),
            is_staff=False,
            is_active=True,
            date_joined=fake.date_time(),
            type_user_id=2,
            clinic_id=clinic.id,
        )
        user.save()