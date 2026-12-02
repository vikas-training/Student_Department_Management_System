import os
BASE_DIR=__import__('pathlib').Path(__file__).resolve().parent.parent
SECRET_KEY=os.getenv('DJANGO_SECRET_KEY','client-development-key-change-me')
DEBUG=os.getenv('DJANGO_DEBUG','true').lower()=='true'
ALLOWED_HOSTS=os.getenv('DJANGO_ALLOWED_HOSTS','127.0.0.1,localhost').split(',')
INSTALLED_APPS=['django.contrib.staticfiles','portal']
MIDDLEWARE=['django.middleware.security.SecurityMiddleware','django.middleware.common.CommonMiddleware']
ROOT_URLCONF='StudentManagementClient.urls'
TEMPLATES=[{'BACKEND':'django.template.backends.django.DjangoTemplates','DIRS':[],'APP_DIRS':True,'OPTIONS':{'context_processors':['django.template.context_processors.request']}}]
WSGI_APPLICATION='StudentManagementClient.wsgi.application'
# Deliberately no DATABASES setting: this project owns no application data.
STATIC_URL='static/'
STATICFILES_DIRS=[BASE_DIR/'portal'/'static']
DEFAULT_AUTO_FIELD='django.db.models.BigAutoField'
API_BASE_URL=os.getenv('API_BASE_URL','http://127.0.0.1:8000/api').rstrip('/')
