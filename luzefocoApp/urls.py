from django.urls import path
from . import views

app_name = 'luzefocoApp'

urlpatterns = [
    path ('sobre/', views.sobre, name = 'sobre')
]