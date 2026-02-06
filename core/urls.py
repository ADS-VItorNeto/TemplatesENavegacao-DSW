from django.urls import path
from django.http import HttpResponse
from . import views 
from core.views import index, portfolio, sobre

urlpatterns =[
    path ('', views.index, name='index'),
    path ('portifolio/', views.portfolio, name='portfolio'),
    path ('sobre', views.sobre, name='sobre')
]

