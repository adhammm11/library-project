# master URLs file for the whole project

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('lib_app.urls')), # goes to lib_app
]


