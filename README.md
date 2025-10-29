# Contacts Django App

This is a small Django project that provides a Contacts CRUD app. It uses SQLite for local development and is prepared for deployment to AWS Elastic Beanstalk.

Quick start (local):

```bash
cd /home/ubuntu/webworkspace
python3 -m venv env
source env/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
# open http://127.0.0.1:8000/contacts/
```

Run tests:

```bash
source env/bin/activate
python manage.py test
```

Deploying to AWS Elastic Beanstalk (summary):

1. Install EB CLI: `pip install awsebcli`
2. Configure AWS CLI: `aws configure`
3. Initialize EB: `eb init -p python-3.11 contacts-app --region YOUR_REGION`
4. Create environment: `eb create contacts-env`
5. Set environment variables (in EB console or with `eb setenv`): `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=False`
6. Deploy: `eb deploy`

Notes:
- The project uses WhiteNoise for static file serving and has a `Procfile` and `.ebextensions/django.config` to run migrations and collectstatic during deployment.
- Do not commit secrets; use environment variables for `DJANGO_SECRET_KEY`.
