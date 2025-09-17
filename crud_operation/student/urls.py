from django.contrib import admin
from django.urls import path,include

from .import views

urlpatterns = [
    path('',views.index),
    path('about',views.about),
    path('add',views.addition),
    path('registration',views.registration),
    path('formsave',views.formsave),
    path('welcome',views.welcome),
    # path('deletestudent/<int:id>',views.deletestudent),
    path('deletestudent',views.deletestudent),
    path('profileupdate',views.profileupdate),
    path('profilesave',views.profilesave),
    path('login',views.login),
    path('logincheck',views.logincheck),
    path('dashboard',views.dashboard),
    path('logout',views.logout),
    path('addcookie',views.addcookie),
    path('viewcookie',views.viewcookie),
    path('fileupload',views.fileupload),
    path('filesave',views.filesave),
]
