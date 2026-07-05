"""
WSGI config for core project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/wsgi/
"""

# import os

# from django.core.wsgi import get_wsgi_application

# os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cv.settings')

# application = get_wsgi_application()



import os
import sys
from dotenv import load_dotenv

path = '/home/alisaberr/My-CV'
if path not in sys.path:
    sys.path.insert(0, path)

load_dotenv(os.path.join(path, '.env'))

os.environ['DJANGO_SETTINGS_MODULE'] = 'cv.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()