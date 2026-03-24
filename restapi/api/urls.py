from . import views
from django.urls import path
from .views import student_list

urlpatterns = [
    path('',views.home),
    path('students/<int:id>/', views.student_list)
]
