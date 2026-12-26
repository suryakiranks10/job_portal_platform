"""
URL configuration for job_portal project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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

from accounts.views import EmployerCreateView
from accounts.views import EmployerProfileRetrieveUpdateDeleteView

from rest_framework.authtoken.views import ObtainAuthToken

from job_management.views import JobListCreateView,JobRetrieveUpdateDeleteView

urlpatterns = [
    path('admin/', admin.site.urls),

    #token
    path('token/',ObtainAuthToken.as_view()),

    #employer
    path("employer/",EmployerCreateView.as_view()),
    path("employer/profile/<int:pk>/",EmployerProfileRetrieveUpdateDeleteView.as_view()),

    #Job
    path("job/",JobListCreateView.as_view()),
    path("job/<int:pk>/",JobRetrieveUpdateDeleteView.as_view()),

    
]
