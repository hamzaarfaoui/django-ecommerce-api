from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('details', views.details, name='details'),
    path('login', views.login, name='login'),
]