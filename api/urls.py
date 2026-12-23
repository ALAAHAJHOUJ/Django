from django.urls import path
from . import views

urlpatterns = [
    path('hello/<str:nom>', views.hello),
    path('recuperer/<str:text>',views.tester),
    path('recuperer/',views.tester1),
    path('Supprimer/<int:id>',views.Supprimer)

]