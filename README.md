# PortfolioPro

Production-ready Django portfolio and resume website with PostgreSQL, Redis, admin-managed content, reusable templates, and AWS free-tier friendly deployment guidance.

## Quick Start in VS Code
```bash
unzip portfolio_pro.zip
cd portfolio_pro
code .
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

## PostgreSQL setup
```sql
CREATE DATABASE portfolio_db;
CREATE USER portfolio_user WITH PASSWORD 'strongpassword';
GRANT ALL PRIVILEGES ON DATABASE portfolio_db TO portfolio_user;
```

Update `.env`:
```env
DEBUG=True
SECRET_KEY=your-secret-key
DJANGO_SETTINGS_MODULE=config.settings.prod
DB_NAME=portfolio_db
DB_USER=portfolio_user
DB_PASSWORD=strongpassword
DB_HOST=127.0.0.1
DB_PORT=5432
REDIS_URL=redis://127.0.0.1:6379/1
CONTACT_RECEIVER_EMAIL=your-email@example.com
```

## Redis setup
Ubuntu:
```bash
sudo apt update
sudo apt install redis-server -y
sudo systemctl enable redis-server
sudo systemctl start redis-server
redis-cli ping
```

## Run locally
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py loaddata fixtures/sample_data.json
python manage.py createsuperuser
python manage.py runserver
```

## Admin
- Home: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

## Folder structure
```text
portfolio_pro/
├── manage.py
├── requirements.txt
├── .env.example
├── README.md
├── config/
│   ├── settings/
│   ├── urls.py
│   ├── wsgi.py
│   ├── asgi.py
│   └── celery.py
├── apps/
│   ├── accounts/
│   ├── portfolio/
│   ├── projects/
│   ├── resume/
│   ├── contact/
│   └── blog/
├── templates/
├── static/
├── media/
├── fixtures/
└── deployment/
```

## AWS free-tier friendly architecture
Use a single **EC2 micro instance** for Django + Gunicorn + Nginx + PostgreSQL + Redis for the lowest beginner cost. RDS is possible for eligible free-tier accounts, but local PostgreSQL on EC2 is simpler and avoids surprise bills. Local Redis on EC2 is the safest beginner choice because ElastiCache free-tier eligibility depends on account cohort and plan.

## EC2 deployment steps
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y python3-pip python3-venv nginx postgresql postgresql-contrib redis-server git
sudo adduser django
sudo usermod -aG www-data django
su - django
git clone <your-repo-url> portfolio_pro
cd portfolio_pro
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Use production settings:
```env
DEBUG=False
DJANGO_SETTINGS_MODULE=config.settings.prod
ALLOWED_HOSTS=your-domain.com,www.your-domain.com,EC2_PUBLIC_IP
SECURE_SSL_REDIRECT=False
CSRF_COOKIE_SECURE=False
SESSION_COOKIE_SECURE=False
```

Then:
```bash
python manage.py migrate
python manage.py loaddata fixtures/sample_data.json
python manage.py collectstatic --noinput
python manage.py createsuperuser
gunicorn --bind 0.0.0.0:8000 config.wsgi:application
```

Copy deployment files:
- `deployment/systemd/gunicorn.service` -> `/etc/systemd/system/gunicorn.service`
- `deployment/nginx/portfolio_pro.conf` -> `/etc/nginx/sites-available/portfolio_pro`

Enable services:
```bash
sudo systemctl daemon-reload
sudo systemctl enable gunicorn
sudo systemctl start gunicorn
sudo ln -s /etc/nginx/sites-available/portfolio_pro /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

## Collect static
```bash
python manage.py collectstatic --noinput
```

## Production checklist
- DEBUG=False
- Strong SECRET_KEY
- ALLOWED_HOSTS set
- HTTPS enabled later with Certbot
- Redis running
- PostgreSQL backups planned
- `python manage.py check --deploy`
- Static files collected
- Superuser created
- Contact email configured

## Roadmap
1. Run locally
2. Update content in admin
3. Replace placeholder links and media
4. Add projects and screenshots
5. Configure contact email
6. Deploy on EC2
7. Add SSL
8. Add S3 later if traffic grows
