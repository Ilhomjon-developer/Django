"""
URL configuration for project_4 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from courses.views import course_list,course_detail
from students.views import stdent_list,student_profile
from exams.views import exam_schedule,exam_results
urlpatterns = [
    path('admin/', admin.site.urls),
    path('courses/', course_list),
    path('course/detail/', course_detail),
    path('students/', stdent_list),
    path('students/profile/', student_profile),
    path('exam/', exam_schedule),
    path('exam/', exam_results)
]
