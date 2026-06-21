#!/bin/bash
set -e
cd /root/.openclaw/workspace/cabinet_belkehal
python3 manage.py makemigrations patients rendezvous soins facturation
python3 manage.py migrate
echo "from django.contrib.auth.models import User; User.objects.filter(username='admin').exists() or User.objects.create_superuser('admin', 'admin@cabinet.dz', 'admin1234')" | python3 manage.py shell
echo "=== SETUP DONE ==="
echo "Superuser: admin / admin1234"
