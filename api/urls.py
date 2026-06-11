from django.urls import path
from .views import CourseApiView, StudentApiView, find

urlpatterns=[
path('courses/', CourseApiView.as_view(), name='courses'),
path('courses/<int:pk>', CourseApiView.as_view(), name='course' ),
path('students/', StudentApiView.as_view(), name='students'),
path('students/<int:pk>', StudentApiView.as_view(), name='student'),
    path('', find)
]