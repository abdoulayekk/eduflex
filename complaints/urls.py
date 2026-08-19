from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('complaints/', views.public_complaints, name='public_complaints'),

    path('student/signup/', views.student_signup, name='student_signup'),
    path('student/login/', views.student_login, name='student_login'),
    path('student/dashboard/', views.student_dashboard, name='student_dashboard'),
    path('student/complaint/<int:pk>/', views.my_complaint_detail, name='my_complaint_detail'),

    path('teacher/login/', views.teacher_login, name='teacher_login'),
    path('teacher/dashboard/', views.teacher_dashboard, name='teacher_dashboard'),
    path('teacher/complaint/<int:pk>/', views.complaint_respond, name='complaint_respond'),

    path('logout/', views.logout_view, name='logout'),
]
