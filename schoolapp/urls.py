"""
URL configuration for schoolapp project.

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
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.Home.as_view(),name='home'),
    path('login',views.Userlogin.as_view(),name='login'),
    path('logout',views.Userlogout.as_view(),name='userlogout'),
    path('register',views.Register.as_view(),name='register'),
    path('addschool',views.AddSchool.as_view(),name='addschool'),
    path('viewschool',views.ViewSchool.as_view(),name='viewschool'),
    path('adminhome',views.Adminhome.as_view(),name='adminhome'),
    path('studenthome',views.Studenthome.as_view(),name='studenthome'),
    path('schooldetail/<int:i>',views.Schooldetail.as_view(),name='schooldetail'),
    path('studentjoin/<int:i>',views.Studentjoin.as_view(),name='studentjoin'),
    path('studentleave',views.Studentleave.as_view(),name='studentleave'),
]
