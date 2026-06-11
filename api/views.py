from django.forms import model_to_dict
from django.http import HttpRequest
from django.shortcuts import render, redirect
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Course, Student

class CourseApiView(APIView):
    def get(self, request:HttpRequest, pk:int=None):
        if not pk:
            courses = Course.objects.all()
            return Response(courses.values())
        else:
            course=Course.objects.get(pk=pk)
            return Response(model_to_dict(course))

    def post(self, request:HttpRequest, pk:int=None):
        if not pk:
            name = request.data.get("name", None)
            description = request.data.get("description", None)
            if name and description:
                category = Course.objects.create(name=name, description=description)
                return Response(model_to_dict(category), status=status.HTTP_201_CREATED)
            return Response({"message": "Xatolik"}, status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response({"message":"Method post not allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)

class StudentApiView(APIView):
    def get(self, request:HttpRequest, pk:int=None):
        if not pk:
            students=Student.objects.all()
            return Response(students.values())
        else:
            student=Student.objects.get(pk=pk)
            return Response(model_to_dict(student))

    def post(self,request:HttpRequest, pk:int=None):
        if not pk:
            full_name = request.data.get("full_name", None)
            phone=request.data.get("phone", None)
            course_id=request.data.get("course_id", None)
            if full_name and phone and course_id:
                student=Student.objects.create(**request.data)
                return Response(model_to_dict(student), status=status.HTTP_201_CREATED)
            return Response({"message": "Xatolik"}, status=status.HTTP_400_BAD_REQUEST)
        else:
                return Response({"message": "Method post not allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)


def find(request:HttpRequest):
    return render(request, 'Findpage.html')




