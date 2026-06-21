#!/bin/bash
set -e
pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate
# Créer superuser si n'existe pas
echo "from django.contrib.auth.models import User; User.objects.filter(username='admin').exists() or User.objects.create_superuser('admin', 'admin@cabinet.dz', 'admin1234')" | python manage.py shell
