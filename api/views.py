from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db import connection
import json


@api_view(['GET'])
def hello(request,nom):

    print(nom)

    try:
      Aux=nom+"bbbb"
      with connection.cursor() as cursor:
        cursor.execute(
            "INSERT INTO exemple (nom) VALUES (%s)"
            ,[Aux]
        )
    except Exception as e:
      print('message:',e)
      return Response({
         "message":"erreur"
      })

    return Response({
        "message": "Succes"
    })



@api_view(['GET'])
def tester(request,text):
    try:
      with connection.cursor() as cursor:

        cursor.execute("SELECT * FROM exemple WHERE nom = %s", [text])
        resultat = cursor.fetchall()

      Liste1=[]

      for element in resultat:
         print(element)

      return Response({
         "Liste":resultat
      })

    except Exception as e:
      print('message:',e)
      return Response({
         "message":"erreur"
      })


@api_view(['POST'])
def tester1(request):
  try:
    print(request.content_type)
  except Exception as e :
   print("message",e)
  return Response({
     "message":"heyhey"
  })



@api_view(['DELETE'])
def Supprimer(request,id):
  try:
      with connection.cursor() as cursor:

        cursor.execute("SELECT * FROM exemple WHERE id = %s", [id])
        resultat = cursor.fetchall()
        if not resultat:
           return Response({
              "message":"element n'existe pas"
           })
        else :
           cursor.execute("DELETE FROM exemple WHERE id = %s", [id])

        return   Response({
           "message":"opération passée avec succes"
        })



  except Exception as e:
      print('message:',e)
      return Response({
         "message":"erreur"
      })
