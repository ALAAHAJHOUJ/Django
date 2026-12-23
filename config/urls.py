from django.urls import path, include
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('api11/',include('api.urls')),
]
